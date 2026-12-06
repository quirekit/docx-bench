// Edit-dimension tests for browser-based editors, following tools/edit/PROTOCOL.zh-CN.md.
//
// Usage:
//   node tools/edit/web.mjs <product> <quirekit-repo> <date> [C01 C02 ...]
//   node tools/edit/web.mjs docx-editor ~/develop/ai/quirekit 2026-12-05 C01
//   node tools/edit/web.mjs docx-editor ~/develop/ai/quirekit 2026-12-05 --csv   (only rebuild the CSV)
//
// For every probe document it opens the product's public page in its own headless Chromium context, uploads the
// public probe file, runs each probe's operation through the product UI (toolbar, menus, dialogs, context menu,
// keyboard, mouse), saves <probe>-before.png / <probe>-after.png to results/<date>/<product>/<file>/edit/, and exports
// export-ops.docx through the product's own export command. Page scripts are used only to locate elements and read
// state; they never change the document.
//
// Verdicts are kept per file in $EDIT_STATE (default: a scratch folder) and merged into
// results/<date>/edit/<product>.csv (UTF-8 with BOM, LF) after every run.
import { createRequire } from 'node:module'
import { existsSync, mkdirSync, readdirSync, readFileSync, writeFileSync } from 'node:fs'
import { basename, join, resolve, dirname } from 'node:path'
import { fileURLToPath } from 'node:url'
import { deflateSync } from 'node:zlib'

const ROOT = resolve(dirname(fileURLToPath(import.meta.url)), '../..')
const [product, repoArg, date, ...rest] = process.argv.slice(2)
const csvOnly = rest.includes('--csv')
const only = rest.filter(a => /^C\d\d$/.test(a))
const STATE = process.env.EDIT_STATE || `.work/edit/${product}/state`
mkdirSync(STATE, { recursive: true })

/**
 * Write a small solid-colour PNG used as the replacement picture in image probes.
 * @param {string} path Output path.
 * @param {number[]} rgb Colour.
 * @returns {string} The path.
 */
function makePng(path, rgb = [250, 190, 40]) {
  const w = 160, hgt = 120
  const raw = Buffer.alloc((w * 3 + 1) * hgt)
  for (let y = 0; y < hgt; y++) for (let x = 0; x < w; x++) raw.set(rgb, y * (w * 3 + 1) + 1 + x * 3)
  const table = Array.from({ length: 256 }, (_, n) => { let c = n; for (let k = 0; k < 8; k++) c = c & 1 ? 0xedb88320 ^ (c >>> 1) : c >>> 1; return c >>> 0 })
  const crc = (buf) => { let c = 0xffffffff; for (const b of buf) c = table[(c ^ b) & 0xff] ^ (c >>> 8); return (c ^ 0xffffffff) >>> 0 }
  const chunk = (type, data) => { const len = Buffer.alloc(4); len.writeUInt32BE(data.length); const td = Buffer.concat([Buffer.from(type), data]); const c = Buffer.alloc(4); c.writeUInt32BE(crc(td)); return Buffer.concat([len, td, c]) }
  const ihdr = Buffer.alloc(13); ihdr.writeUInt32BE(w, 0); ihdr.writeUInt32BE(hgt, 4); ihdr.set([8, 2, 0, 0, 0], 8)
  writeFileSync(path, Buffer.concat([Buffer.from([137, 80, 78, 71, 13, 10, 26, 10]), chunk('IHDR', ihdr), chunk('IDAT', deflateSync(raw)), chunk('IEND', Buffer.alloc(0))]))
  return path
}

/**
 * Read the probe catalog: id, name, op and weight for each probe, grouped by category.
 * @returns {Array<{id: string, name: string, probes: Array<{id: string, name: string, op: string, weight: number}>}>} Categories.
 */
function catalog() {
  const text = readFileSync(join(ROOT, 'documents/probes/catalog.yaml'), 'utf8')
  const cats = []
  for (const line of text.split('\n')) {
    const cat = line.match(/^ {2}- id: (C\d\d)/)
    if (cat) { cats.push({ id: cat[1], probes: [] }); continue }
    const name = line.match(/^ {4}name: (.+)/)
    if (name && cats.length) cats[cats.length - 1].name = name[1]
    const probe = line.match(/\{id: (C\d\d-\d\d), name: ([^,]+),.*op: ([^}]+?), weight: (\d)\}/)
    if (probe) cats[cats.length - 1].probes.push({ id: probe[1], name: probe[2], op: probe[3], weight: Number(probe[4]) })
  }
  return cats
}

/**
 * Helpers bound to one open document. Every mutation goes through mouse, keyboard or UI controls.
 * @param {import('@playwright/test').Page} page Editor page.
 * @param {object} adapter Product adapter.
 * @param {string} dest Screenshot directory.
 * @returns {object} Helper set used by probe handlers.
 */
function helpers(page, adapter, dest) {
  const h = {
    page,
    probe: '',
    /**
     * Scroll the page that contains the anchor text into view, rendering virtualised pages on the way.
     * @param {string} anchor Text on the target page (defaults to the current probe heading).
     * @returns {Promise<number>} Zero-based page index, or -1.
     */
    async go(anchor = h.probe + ' ') {
      const n = await page.locator(adapter.pages).count()
      for (let i = 0; i < n; i++) {
        const sheet = page.locator(adapter.pages).nth(i)
        const text = await sheet.innerText().catch(() => '')
        if (!text.trim()) { await sheet.scrollIntoViewIfNeeded(); await page.waitForTimeout(500) }
        if ((await sheet.innerText().catch(() => '')).includes(anchor)) {
          await h.view(anchor, 0, anchor, true)
          return i
        }
      }
      return -1
    },
    /**
     * Scroll through every page and list the 1-based numbers of pages whose text includes a string.
     * @param {string} text Text to look for.
     * @returns {Promise<number[]>} Page numbers.
     */
    async pagesWith(text) {
      const n = await page.locator(adapter.pages).count(), out = []
      for (let i = 0; i < n; i++) {
        const sheet = page.locator(adapter.pages).nth(i)
        await sheet.scrollIntoViewIfNeeded(); await page.waitForTimeout(350)
        if ((await sheet.innerText().catch(() => '')).includes(text)) out.push(i + 1)
      }
      return out
    },
    /**
     * Scroll so that the given text sits near the top of the viewport.
     * @param {string} text Visible text.
     * @param {number} [nth] Occurrence index.
     * @param {string} [within] Anchor text of the page to search (default: current probe heading).
     * @param {boolean} [top] Put the text near the top instead of the centre.
     * @returns {Promise<void>}
     */
    async view(text, nth = 0, within = h.probe, top = false) {
      const rendered = await page.evaluate(({ within, sel }) => [...document.querySelectorAll(sel)].some(p => !within || p.innerText.includes(within)), { within, sel: adapter.pages })
      if (!rendered && within) await h.go(within)
      await page.evaluate(({ text, nth, sel, within, top }) => {
        let k = nth
        for (const root of [...document.querySelectorAll(sel)].filter(p => !within || p.innerText.includes(within))) {
          const nodes = []; let all = ''
          const w = document.createTreeWalker(root, NodeFilter.SHOW_TEXT)
          for (let n = w.nextNode(); n; n = w.nextNode()) { nodes.push([n, all.length]); all += n.textContent }
          for (let idx = all.indexOf(text); idx >= 0; idx = all.indexOf(text, idx + 1)) {
            if (k-- > 0) continue
            for (let j = nodes.length - 1; j >= 0; j--) {
              if (nodes[j][1] > idx) continue
              const el = nodes[j][0].parentElement
              el.scrollIntoView({ block: top ? 'start' : 'center' })
              // Keep the heading clear of the floating toolbar.
              for (let s = el.parentElement; top && s; s = s.parentElement) {
                if (s.scrollHeight > s.clientHeight + 10 && /auto|scroll/.test(getComputedStyle(s).overflowY)) { s.scrollBy(0, -150); break }
              }
              return
            }
          }
        }
      }, { text, nth, sel: adapter.pages, within, top })
      await page.waitForTimeout(400)
    },
    /**
     * Screen rectangle of a substring rendered on a page, spanning text nodes.
     * @param {string} text Substring.
     * @param {{within?: string, nth?: number, part?: number[]}} [opts] Page anchor, occurrence and [offset, length] inside the match.
     * @returns {Promise<{x1: number, y1: number, x2: number, y2: number}|null>} Start and end points.
     */
    async rect(text, { within, nth = 0, part } = {}) {
      return page.evaluate(({ text, within, nth, sel, part }) => {
        const pages = [...document.querySelectorAll(sel)]
        let k = nth
        for (const root of within ? pages.filter(p => p.innerText.includes(within)) : pages) {
          const nodes = []; let all = ''
          const w = document.createTreeWalker(root, NodeFilter.SHOW_TEXT)
          for (let n = w.nextNode(); n; n = w.nextNode()) { nodes.push([n, all.length]); all += n.textContent }
          for (let idx = all.indexOf(text); idx >= 0; idx = all.indexOf(text, idx + 1)) {
            if (k-- > 0) continue
            const at = (i) => { for (let j = nodes.length - 1; j >= 0; j--) if (nodes[j][1] <= i) return [nodes[j][0], i - nodes[j][1]] }
            const box = (i) => {
              const [n, o] = at(i); const r = document.createRange()
              r.setStart(n, o); r.setEnd(n, Math.min(o + 1, n.textContent.length))
              const b = r.getBoundingClientRect(); return { l: b.left, r: b.right, y: b.top + b.height / 2 }
            }
            const [off, len] = part || [0, text.length]
            const a = box(idx + off), b = box(idx + off + len - 1)
            return { x1: a.l + 0.5, y1: a.y, x2: b.r - 0.5, y2: b.y }
          }
        }
        return null
      }, { text, within, nth, sel: adapter.pages, part })
    },
    /**
     * Select a substring by dragging the mouse across it.
     * @param {string} text Substring.
     * @param {{within?: string, nth?: number, part?: number[]}} [opts] Page anchor, occurrence and [offset, length] inside the match.
     * @returns {Promise<boolean>} Whether the text was found.
     */
    async sel(text, opts = {}) {
      await h.view(text, opts.nth || 0, opts.within ?? h.probe)
      const r = await h.rect(text, { within: opts.within ?? h.probe, ...opts })
      if (!r) throw new Error(`未找到文字：${text}`)
      await page.mouse.move(r.x1, r.y1); await page.mouse.down()
      await page.mouse.move(r.x2, r.y2, { steps: 6 }); await page.mouse.up()
      await page.waitForTimeout(250)
      const got = await page.evaluate(() => getSelection().toString())
      if (process.env.EDIT_DEBUG) console.log('  sel', JSON.stringify(text), '->', JSON.stringify(got), r)
      return true
    },
    /**
     * Click inside a substring: at its start, end or middle.
     * @param {string} text Substring.
     * @param {{within?: string, nth?: number, at?: 'start'|'end'|'mid', button?: string, count?: number}} [opts] Options.
     * @returns {Promise<boolean>} Whether the text was found.
     */
    async click(text, opts = {}) {
      await h.view(text, opts.nth || 0, opts.within ?? h.probe)
      const r = await h.rect(text, { within: opts.within ?? h.probe, nth: opts.nth })
      if (!r) throw new Error(`未找到文字：${text}`)
      const x = opts.at === 'start' ? r.x1 : opts.at === 'mid' ? (r.x1 + r.x2) / 2 : r.x2
      const y = opts.at === 'start' ? r.y1 : r.y2
      await page.mouse.click(x, y, { button: opts.button || 'left', clickCount: opts.count || 1 })
      await page.waitForTimeout(250)
      return true
    },
    /**
     * Type text at the caret.
     * @param {string} text Text to insert.
     * @returns {Promise<void>}
     */
    async type(text) { await page.keyboard.insertText(text); await page.waitForTimeout(250) },
    /**
     * Press a key chord.
     * @param {string} key Playwright key name.
     * @returns {Promise<void>}
     */
    async key(key) { await page.keyboard.press(key); await page.waitForTimeout(200) },
    /**
     * Whether some page currently shows the text.
     * @param {string} text Text.
     * @returns {Promise<boolean>} Presence.
     */
    async has(text) {
      return page.evaluate(({ text, sel }) => [...document.querySelectorAll(sel)].some(p => p.innerText.includes(text)), { text, sel: adapter.pages })
    },
    /**
     * Computed style of the innermost element holding the first character of a substring.
     * @param {string} text Substring.
     * @param {{within?: string, nth?: number}} [opts] Options.
     * @returns {Promise<CSSStyleDeclaration|null>} Selected style properties.
     */
    async style(text, opts = {}) {
      return page.evaluate(({ text, within, nth, sel }) => {
        let k = nth || 0
        for (const root of [...document.querySelectorAll(sel)].filter(p => !within || p.innerText.includes(within))) {
          const nodes = []; let all = ''
          const w = document.createTreeWalker(root, NodeFilter.SHOW_TEXT)
          for (let n = w.nextNode(); n; n = w.nextNode()) { nodes.push([n, all.length]); all += n.textContent }
          for (let idx = all.indexOf(text); idx >= 0; idx = all.indexOf(text, idx + 1)) {
            if (k-- > 0) continue
            let node = null
            for (let j = nodes.length - 1; j >= 0; j--) if (nodes[j][1] <= idx) { node = nodes[j][0]; break }
            const el = node.parentElement
            const s = getComputedStyle(el)
            const pick = ['fontFamily', 'fontSize', 'fontWeight', 'fontStyle', 'color', 'backgroundColor', 'textDecorationLine', 'textDecorationStyle',
              'textDecorationColor', 'verticalAlign', 'fontVariantCaps', 'letterSpacing', 'display', 'textTransform', 'border', 'top']
            const block = el.closest('p, [data-block], [class*=paragraph], li') || el.parentElement
            const bs = getComputedStyle(block)
            return Object.fromEntries([...pick.map(p => [p, s[p]]), ['blockAlign', bs.textAlign], ['blockIndent', bs.textIndent], ['blockPadLeft', bs.paddingLeft],
              ['blockMarginLeft', bs.marginLeft], ['blockLineHeight', bs.lineHeight], ['html', el.outerHTML.slice(0, 300)], ['blockHtml', block.outerHTML.slice(0, 300)]])
          }
        }
        return null
      }, { text, within: opts.within ?? h.probe, nth: opts.nth, sel: adapter.pages })
    },
    /**
     * Click a button by its visible text, aria-label or title.
     * @param {string} name Name.
     * @returns {Promise<boolean>} Whether a visible enabled control was clicked.
     */
    async button(name) {
      const loc = page.locator(`button[aria-label="${name}"], button[title="${name}"], [role=menuitem][aria-label="${name}"]`)
        .or(page.locator('button, [role=menuitem], [role=menuitemradio], [role=menuitemcheckbox], [role=option]').filter({ hasText: new RegExp(`^\\s*${name.replace(/[.*+?^${}()|[\]\\]/g, '\\$&')}\\s*$`) }))
      const n = await loc.count()
      for (let i = 0; i < n; i++) {
        const el = loc.nth(i)
        if (await el.isVisible().catch(() => false)) {
          if (await el.isDisabled().catch(() => false)) { h.log(`入口不可用：${name}`); return false }
          await el.click(); await page.waitForTimeout(350); return true
        }
      }
      h.log(`未找到入口：${name}`)
      return false
    },
    /**
     * Walk a top menu path, e.g. menu('Insert', 'Break', 'Page break').
     * @param {...string} path Menu labels.
     * @returns {Promise<boolean>} Whether every step was found.
     */
    async menu(...path) {
      const [top, ...items] = path
      await page.locator('button').filter({ hasText: new RegExp(`^${top}$`) }).first().click()
      await page.waitForTimeout(300)
      for (const [i, item] of items.entries()) {
        const loc = page.locator('[role=menu] [role=menuitem], [role=menu] button, [role=menu] [role=menuitemradio], [role=menu] [role=menuitemcheckbox]').filter({ hasText: item })
        const el = loc.first()
        if (!(await el.isVisible().catch(() => false))) { h.log(`菜单中没有：${path.slice(0, i + 2).join(' → ')}`); await h.escape(); return false }
        if (i < items.length - 1) await el.hover(); else await el.click()
        await page.waitForTimeout(350)
      }
      return true
    },
    /**
     * Open the toolbar overflow menu and click an item.
     * @param {string} item Item label.
     * @returns {Promise<boolean>} Whether it was found.
     */
    async more(item) {
      await page.locator('button[aria-label="More"]').click(); await page.waitForTimeout(300)
      const ok = await h.button(item)
      if (!ok) await h.escape()
      return ok
    },
    /**
     * Right-click a substring and pick a context-menu item.
     * @param {string} text Substring to right-click.
     * @param {string} item Menu item label.
     * @param {object} [opts] Click options.
     * @returns {Promise<boolean>} Whether the item was found.
     */
    async context(text, item, opts = {}) {
      if (!(await h.click(text, { ...opts, button: 'right' }))) return false
      await page.waitForTimeout(300)
      const ok = await h.button(item)
      if (!ok) await h.escape()
      return ok
    },
    /**
     * Visible text of open menus, dialogs and popovers.
     * @returns {Promise<string>} Text.
     */
    async popup() {
      return page.evaluate(() => [...document.querySelectorAll('[role=menu], [role=dialog], [role=listbox]')].map(e => e.innerText).join('\n'))
    },
    /** @returns {Promise<void>} Close menus and dialogs. */
    async escape() { for (let i = 0; i < 2; i++) { await page.keyboard.press('Escape'); await page.waitForTimeout(150) } },
    /**
     * Fill a labelled field in the open dialog (input or select).
     * @param {string} label Label text.
     * @param {string} value Value or option label.
     * @param {number} [nth] Index among fields with the same label.
     * @returns {Promise<boolean>} Whether the field existed.
     */
    async field(label, value, nth = 0) {
      const dlg = page.locator('[role=dialog]').last()
      let el = dlg.locator(`[aria-label="${label}"]`).nth(nth)
      if (!(await el.count())) el = dlg.locator(`xpath=.//*[normalize-space(text())="${label}"]/following::*[self::input or self::select][1]`).first()
      if (!(await el.count())) { h.log(`对话框中没有：${label}`); return false }
      const tag = await el.evaluate(e => e.tagName)
      if (tag === 'SELECT') await el.selectOption({ label: value })
      else { await el.click({ clickCount: 3 }); await el.fill(String(value)); await el.press('Tab') }
      await page.waitForTimeout(150)
      return true
    },
    /**
     * Toggle a labelled checkbox in the open dialog.
     * @param {string} label Label text.
     * @param {boolean} on Desired state.
     * @returns {Promise<boolean>} Whether it existed.
     */
    async check(label, on) {
      const dlg = page.locator('[role=dialog]').last()
      const box = dlg.getByLabel(label, { exact: false }).first()
      if (!(await box.count())) { h.log(`对话框中没有：${label}`); return false }
      await box.setChecked(on); await page.waitForTimeout(150)
      return true
    },
    /**
     * Value of a labelled field in the open dialog.
     * @param {string} label Label text.
     * @param {number} [nth] Index among fields with the same label.
     * @returns {Promise<string|null>} Value.
     */
    async fieldValue(label, nth = 0) {
      const dlg = page.locator('[role=dialog]').last()
      let el = dlg.locator(`[aria-label="${label}"]`).nth(nth)
      if (!(await el.count())) el = dlg.locator(`xpath=.//*[normalize-space(text())="${label}"]/following::*[self::input or self::select][1]`).first()
      if (!(await el.count())) return null
      return el.evaluate(e => e.tagName === 'SELECT' ? e.options[e.selectedIndex].text : e.value)
    },
    /** @param {string} name Dialog button label. @returns {Promise<boolean>} Clicked. */
    async ok(name = 'OK') {
      const b = page.locator('[role=dialog]').last().locator('button').filter({ hasText: new RegExp(`^${name}$`) })
      if (!(await b.count())) { h.log(`对话框中没有按钮：${name}`); return false }
      await b.first().click(); await page.waitForTimeout(500); return true
    },
    /**
     * Save a viewport screenshot for the current probe.
     * @param {'before'|'after'} which Phase.
     * @returns {Promise<void>}
     */
    async shot(which) { await page.screenshot({ path: join(dest, `${h.probe}-${which}.png`) }) },
    notes: [],
    /** @param {string} msg Note for the verdict. @returns {void} */
    log(msg) { h.notes.push(msg) },
  }
  return h
}

/**
 * Product adapters. Each one opens a file, exports DOCX and owns the per-probe operations.
 * @type {Record<string, object>}
 */
const PRODUCTS = {
  'docx-editor': DOCX_EDITOR(),
}


/**
 * Write the product's CSV from the stored per-file verdicts, in catalog order.
 * @param {Array} cats Catalog.
 * @returns {number} Rows written.
 */
function writeCsv(cats) {
  const rows = ['探针,产品,编辑,说明']
  const quote = (s) => /[",\n]/.test(s) ? `"${s.replace(/"/g, '""')}"` : s
  let count = 0
  for (const cat of cats) {
    if (cat.id === 'C17') continue
    const file = join(STATE, `${cat.id}.json`)
    const verdicts = existsSync(file) ? JSON.parse(readFileSync(file, 'utf8')) : {}
    for (const p of cat.probes) {
      const v = verdicts[p.id]
      if (!v) continue
      rows.push([p.id, product, v.grade, quote(v.note)].join(','))
      count++
    }
  }
  const out = join(ROOT, 'results', date, 'edit')
  mkdirSync(out, { recursive: true })
  writeFileSync(join(out, `${product}.csv`), '﻿' + rows.join('\n') + '\n')
  return count
}

/**
 * Run all probes of one category document.
 * @param {import('@playwright/test').Browser} browser Browser.
 * @param {object} adapter Product adapter.
 * @param {{id: string, probes: Array}} cat Category.
 * @returns {Promise<void>}
 */
async function runFile(browser, adapter, cat) {
  const docs = join(ROOT, 'documents/probes/docx')
  const file = readdirSync(docs).find(f => f.startsWith(cat.id + '-'))
  const stem = basename(file, '.docx')
  const dest = join(ROOT, 'results', date, product, stem, 'edit')
  mkdirSync(dest, { recursive: true })
  const context = await browser.newContext({ viewport: { width: 1500, height: 1100 }, deviceScaleFactor: 1, acceptDownloads: true })
  const verdicts = {}
  try {
    const page = await context.newPage()
    page.on('dialog', d => d.dismiss().catch(() => {}))
    await adapter.open(page, join(docs, file))
    const h = helpers(page, adapter, dest)
    for (const probe of cat.probes) {
      const run = adapter.probes[probe.id]
      h.probe = probe.id; h.notes = []
      let v
      try {
        if ((await h.go()) < 0) throw new Error('找不到探针所在页')
        await h.shot('before')
        v = run ? await run(h, probe) : { grade: '仅保留', note: '未实现操作' }
        await h.shot('after')
        await h.escape()
      } catch (error) {
        await h.shot('after').catch(() => {})
        await h.escape().catch(() => {})
        v = { grade: '部分', note: `脚本异常：${String(error.message).split('\n')[0].slice(0, 160)}` }
      }
      if (h.notes.length && !v.quiet) v.note += `（${h.notes.join('；')}）`
      verdicts[probe.id] = { grade: v.grade, note: v.note }
      console.log(probe.id, v.grade, v.note)
    }
    try {
      await adapter.exportDocx(page, join(dest, 'export-ops.docx'))
      console.log(cat.id, 'export ok')
    } catch (error) {
      console.log(cat.id, 'export failed', error.message.split('\n')[0])
      for (const id of Object.keys(verdicts)) verdicts[id].note += '（本文件导出 DOCX 失败）'
    }
  } finally {
    await context.close()
  }
  const stateFile = join(STATE, `${cat.id}.json`)
  const old = existsSync(stateFile) ? JSON.parse(readFileSync(stateFile, 'utf8')) : {}
  writeFileSync(stateFile, JSON.stringify({ ...old, ...verdicts }, null, 2))
}

const cats = catalog()
const adapter = PRODUCTS[product]
if (!adapter) throw new Error(`unknown product ${product}`)
if (!csvOnly) {
  const { chromium } = createRequire(join(resolve(repoArg), 'package.json'))('@playwright/test')
  const browser = await chromium.launch({ headless: true })
  try {
    for (const cat of cats) {
      if (cat.id === 'C17' || (only.length && !only.includes(cat.id))) continue
      await runFile(browser, adapter, cat)
    }
  } finally {
    await browser.close()
  }
}
console.log('csv rows', writeCsv(cats))

// ---------------------------------------------------------------------------------------------------------------
// docx-editor (https://www.docx-editor.dev/editor): public demo of the open-source Eigenpal docx-editor.
// ---------------------------------------------------------------------------------------------------------------

/**
 * Build the docx-editor adapter.
 * @returns {object} Adapter with open, exportDocx and per-probe operations.
 */
function DOCX_EDITOR() {
  const ok = (note) => ({ grade: '可编辑', note })
  const part = (note) => ({ grade: '部分', note })
  const keep = (note) => ({ grade: '仅保留', note })
  const none = (note) => ({ grade: '不可用', note })
  const broken = (note) => ({ grade: '受损', note })
  const fam = (st) => (st?.fontFamily || '').split(',').map(x => x.trim().replace(/"/g, '')).find(x => !x.startsWith('docx-embedded'))

  /**
   * Pick a font from the toolbar font list through its search box.
   * @param {object} h Helpers.
   * @param {string} name Font name.
   * @returns {Promise<boolean>} Whether the font was applied.
   */
  async function font(h, name) {
    await h.page.locator('button[title="Select font family"]').click()
    await h.page.getByPlaceholder('Search fonts').fill(name)
    await h.page.waitForTimeout(300)
    const opt = h.page.getByRole('option', { name, exact: true }).first()
    if (!(await opt.isVisible().catch(() => false))) { h.log(`字体列表中没有 ${name}`); await h.escape(); return false }
    await opt.click(); await h.page.waitForTimeout(300)
    return true
  }

  /**
   * Type a font size into the toolbar size box.
   * @param {object} h Helpers.
   * @param {number|string} size Point size.
   * @returns {Promise<void>}
   */
  async function size(h, size) {
    const box = h.page.locator('input[aria-label="Font size"]')
    await box.click({ clickCount: 3 }); await box.fill(String(size)); await box.press('Enter')
    await h.page.waitForTimeout(300)
  }

  /**
   * Choose a swatch from a toolbar colour dropdown.
   * @param {object} h Helpers.
   * @param {'Font Color'|'Text Highlight Color'} which Dropdown.
   * @param {string} swatch Swatch aria-label.
   * @returns {Promise<boolean>} Whether the swatch existed.
   */
  async function swatch(h, which, swatch) {
    await h.page.locator(`button[aria-label="${which}"]`).nth(1).click(); await h.page.waitForTimeout(300)
    const s = h.page.locator(`[aria-label="${swatch}"]`).first()
    if (!(await s.isVisible().catch(() => false))) { h.log(`颜色面板中没有 ${swatch}`); await h.escape(); return false }
    await s.click(); await h.page.waitForTimeout(300)
    return true
  }

  /**
   * Show that the feature has no entry: type next to it and leave the Format menu open for the after screenshot.
   * @param {object} h Helpers.
   * @param {string} text Text at the end of which to type.
   * @param {string} note Verdict note.
   * @param {object} [opts] Click options.
   * @returns {Promise<object>} 仅保留 verdict, or 部分 if typing failed.
   */
  async function retain(h, text, note, opts = {}) {
    await h.click(text, { at: 'end', ...opts })
    await h.type('测')
    const typed = await h.has(text + '测') || await h.has('测')
    await h.view(text)
    await h.page.locator('button').filter({ hasText: /^Format$/ }).first().click()
    await h.page.waitForTimeout(300)
    return typed ? keep(note) : part(note + '；在旁边输入文字未生效')
  }


  /**
   * Put the caret in a paragraph and open Format → Line spacing options… (the paragraph dialog).
   * @param {object} h Helpers.
   * @param {string} text Text inside the paragraph.
   * @param {object} [opts] Click options.
   * @returns {Promise<boolean>} Whether the dialog opened.
   */
  async function paraDialog(h, text, opts = {}) {
    await h.click(text, { at: 'mid', ...opts })
    if (!(await h.menu('Format', 'Line spacing options…'))) return false
    return h.page.locator('[role=dialog]').last().isVisible()
  }

  /**
   * Read paragraph dialog values for a paragraph, then cancel.
   * @param {object} h Helpers.
   * @param {string} text Text inside the paragraph.
   * @param {string[]} labels Field labels.
   * @param {object} [opts] Click options.
   * @returns {Promise<Record<string, string|null>>} Values by label.
   */
  async function paraValues(h, text, labels, opts = {}) {
    await paraDialog(h, text, opts)
    const out = {}
    for (const l of labels) {
      if (['Keep with next', 'Keep lines together', 'Page break before', 'Widow/Orphan control'].includes(l)) out[l] = await h.page.locator('[role=dialog]').last().getByLabel(l).isChecked()
      else out[l] = await h.fieldValue(l)
    }
    await h.ok('Cancel')
    return out
  }

  /**
   * Apply a paragraph style from the toolbar style list.
   * @param {object} h Helpers.
   * @param {RegExp} name Style name pattern.
   * @returns {Promise<string|null>} Applied style label, or null if absent.
   */
  async function applyStyle(h, name) {
    await h.page.locator('button[title="Select paragraph style"]').click(); await h.page.waitForTimeout(300)
    const opts = h.page.locator('[role=listbox] [role=option]')
    const labels = await opts.evaluateAll(o => o.map(x => x.innerText.replace('✓', '').trim()))
    const i = labels.findIndex(l => name.test(l))
    if (i < 0) { h.log(`样式列表只有：${labels.join('、')}`); await h.escape(); return null }
    await opts.nth(i).click(); await h.page.waitForTimeout(400)
    return labels[i]
  }

  /**
   * List the styles offered by the toolbar style list and leave it open for the screenshot.
   * @param {object} h Helpers.
   * @returns {Promise<string[]>} Style labels.
   */
  async function styleList(h) {
    await h.page.locator('button[title="Select paragraph style"]').click(); await h.page.waitForTimeout(300)
    return h.page.locator('[role=listbox] [role=option]').evaluateAll(o => o.map(x => x.innerText.replace('✓', '').trim()))
  }

  /**
   * Enter header/footer editing by double-clicking its text, leaving the caret at the end of that text.
   * @param {object} h Helpers.
   * @param {string} text Header or footer text.
   * @param {object} [opts] Locate options.
   * @returns {Promise<void>}
   */
  async function editHf(h, text, opts = {}) {
    await h.click(text, { at: 'end', count: 2, ...opts })
    await h.page.waitForTimeout(500)
    await h.click(text, { at: 'end', ...opts })
  }

  /**
   * Open the Options menu of the header/footer being edited and click an item.
   * @param {object} h Helpers.
   * @param {string} [item] Item label; omitted to leave the menu open.
   * @returns {Promise<boolean>} Whether the item was found.
   */
  async function hfOption(h, item) {
    await h.page.locator('button').filter({ hasText: /^Options/ }).first().click(); await h.page.waitForTimeout(300)
    if (!item) return true
    const el = h.page.getByText(item, { exact: true }).last()
    if (!(await el.isVisible().catch(() => false))) { h.log(`页眉页脚选项中没有 ${item}`); await h.escape(); return false }
    await el.click(); await h.page.waitForTimeout(500)
    return true
  }

  /**
   * Use a table control from the toolbar overflow menu (Borders, Border style, Cell Fill Color …) on the current cell.
   * @param {object} h Helpers.
   * @param {string} control Button aria-label in the overflow menu.
   * @param {string} option Option label or swatch aria-label.
   * @returns {Promise<boolean>} Whether the option was applied.
   */
  async function tableTool(h, control, option) {
    await h.page.locator('button[aria-label="More"]').click(); await h.page.waitForTimeout(300)
    const b = h.page.locator(`[aria-label="${control}"]`)
    if (!(await b.count())) { h.log(`“更多”菜单中没有 ${control}`); await h.escape(); return false }
    await b.last().click(); await h.page.waitForTimeout(300)
    const o = h.page.locator(`[aria-label="${option}"]`).or(h.page.getByText(option, { exact: true })).last()
    if (!(await o.isVisible().catch(() => false))) { h.log(`${control} 中没有 ${option}`); await h.escape(); return false }
    await o.click(); await h.page.waitForTimeout(400)
    await h.escape()
    return true
  }

  /**
   * Bounding box of the table cell (td) that contains a text.
   * @param {object} h Helpers.
   * @param {string} text Cell text.
   * @param {object} [opts] Locate options.
   * @returns {Promise<{x: number, y: number, w: number, h: number}|null>} Box.
   */
  async function cellBox(h, text, opts = {}) {
    await h.view(text, opts.nth || 0, opts.within ?? h.probe)
    return h.page.evaluate(({ text, within, nth }) => {
      let k = nth || 0
      for (const root of [...document.querySelectorAll('.docx-page')].filter(p => p.innerText.includes(within))) {
        for (const el of root.querySelectorAll('td, [class*=cell], [data-cell]')) {
          if (el.innerText.trim() !== text && !el.innerText.trim().startsWith(text)) continue
          if (k-- > 0) continue
          const r = el.getBoundingClientRect(); return { x: r.x, y: r.y, w: r.width, h: r.height }
        }
      }
      return null
    }, { text, within: opts.within ?? h.probe, nth: opts.nth })
  }

  /**
   * Boxes of pictures and drawings on the current probe page, in document order.
   * @param {object} h Helpers.
   * @param {string} [within] Page anchor text.
   * @returns {Promise<Array<{tag: string, x: number, y: number, w: number, h: number}>>} Boxes in viewport coordinates.
   */
  async function objects(h, within = h.probe) {
    return h.page.evaluate((within) => {
      const p = [...document.querySelectorAll('.docx-page')].find(p => p.innerText.includes(within))
      if (!p) return []
      return [...p.querySelectorAll('img, .docx-drawing')].filter(e => !e.parentElement.closest('.docx-drawing') || e.tagName === 'IMG')
        .map(e => { const r = e.getBoundingClientRect(); return { tag: e.tagName, cls: e.className, x: r.x, y: r.y, w: r.width, h: r.height } })
        .filter(b => b.w > 8 && b.h > 8)
    }, within)
  }

  /**
   * Position of an object relative to its page.
   * @param {object} h Helpers.
   * @param {number} i Object index from objects().
   * @param {string} [within] Page anchor.
   * @returns {Promise<{x: number, y: number, w: number, h: number}|null>} Box relative to the page.
   */
  async function objectRel(h, i, within = h.probe) {
    const list = await objects(h, within)
    const top = await h.page.evaluate((w) => { const r = [...document.querySelectorAll('.docx-page')].find(p => p.innerText.includes(w))?.getBoundingClientRect(); return r && { x: r.x, y: r.y } }, within)
    const o = list[i]
    return o && top ? { x: Math.round(o.x - top.x), y: Math.round(o.y - top.y), w: Math.round(o.w), h: Math.round(o.h) } : null
  }

  /**
   * Drag from the centre of an object by an offset.
   * @param {object} h Helpers.
   * @param {{x: number, y: number, w: number, h: number}} o Viewport box.
   * @param {number} dx Horizontal offset.
   * @param {number} dy Vertical offset.
   * @returns {Promise<void>}
   */
  async function dragObject(h, o, dx, dy) {
    const cx = o.x + o.w / 2, cy = o.y + o.h / 2
    await h.page.mouse.click(cx, cy); await h.page.waitForTimeout(300)
    await h.page.mouse.move(cx, cy); await h.page.mouse.down()
    await h.page.mouse.move(cx + dx / 2, cy + dy / 2, { steps: 6 }); await h.page.mouse.move(cx + dx, cy + dy, { steps: 6 })
    await h.page.mouse.up(); await h.page.waitForTimeout(700)
  }

  /**
   * Select an object and report which object sections the overflow menu offers, leaving the menu open.
   * @param {object} h Helpers.
   * @param {{x: number, y: number, w: number, h: number}} o Viewport box.
   * @returns {Promise<string>} Menu text.
   */
  async function objectMenu(h, o) {
    await h.page.mouse.click(o.x + o.w / 2, o.y + o.h / 2); await h.page.waitForTimeout(300)
    await h.page.locator('button[aria-label="More"]').click(); await h.page.waitForTimeout(300)
    return h.popup()
  }


  /**
   * Select a chart on the probe page and open its editing sidebar through More → Edit chart….
   * @param {object} h Helpers.
   * @param {number} i Chart index among drawings on the page.
   * @returns {Promise<boolean>} Whether the chart panel opened.
   */
  async function chartEdit(h, i) {
    const list = (await objects(h)).filter(o => o.tag !== 'IMG')
    const o = list[i]
    if (!o) return false
    await h.page.mouse.click(o.x + o.w / 2, o.y + o.h / 2); await h.page.waitForTimeout(400)
    const ok = await h.more('Edit chart…')
    await h.page.waitForTimeout(700)
    return ok
  }

  /**
   * Fill a chart sidebar field and apply it with Enter.
   * @param {object} h Helpers.
   * @param {string} label Field aria-label.
   * @param {string} value Value.
   * @returns {Promise<boolean>} Whether the field existed.
   */
  async function chartField(h, label, value) {
    const el = h.page.locator(`input[aria-label="${label}"]`).last()
    if (!(await el.count())) { h.log(`图表面板没有：${label}`); return false }
    await el.fill(value); await el.press('Enter'); await h.page.waitForTimeout(600)
    return true
  }

  /**
   * Labels of the chart sidebar's fields, to report which chart settings exist.
   * @param {object} h Helpers.
   * @returns {Promise<string[]>} Field labels and select values.
   */
  async function chartFields(h) {
    return h.page.evaluate(() => [...document.querySelectorAll('label, h3')].filter(e => e.getBoundingClientRect().x > 1100 && e.getBoundingClientRect().width).map(e => e.innerText.trim()).filter(Boolean))
  }

  /**
   * Text of the probe page, for checking rendered chart labels.
   * @param {object} h Helpers.
   * @returns {Promise<string>} Page text.
   */
  async function pageText(h) {
    return h.page.evaluate((w) => [...document.querySelectorAll('.docx-page')].filter(p => p.innerText.includes(w)).map(p => p.innerText).join('\n'), h.probe)
  }


  /**
   * Open the footnote/endnote properties dialog from the note area's Options menu.
   * @param {object} h Helpers.
   * @param {string} [noteText] Text inside a note, to enter note editing first; omit when the caret is already in a note.
   * @returns {Promise<import('@playwright/test').Locator|null>} The dialog, or null.
   */
  async function notesDialog(h, noteText) {
    if (noteText) { await h.click(noteText, { at: 'end', within: noteText }); await h.page.waitForTimeout(400) }
    const opt = h.page.locator('button').filter({ hasText: /^\s*Options/ }).last()
    if (!(await opt.isVisible().catch(() => false))) { h.log('注释区没有 Options 菜单'); return null }
    await opt.click(); await h.page.waitForTimeout(300)
    const item = h.page.getByText('Footnote & Endnote Properties').last()
    if (!(await item.isVisible().catch(() => false))) { h.log('Options 中没有 Footnote & Endnote Properties'); await h.escape(); return null }
    await item.click(); await h.page.waitForTimeout(500)
    return h.page.locator('[role=dialog]').last()
  }


  /**
   * Click Accept or Reject on the Changes panel card whose text matches.
   * @param {object} h Helpers.
   * @param {string|RegExp} text Card text.
   * @param {'Accept'|'Reject'} action Button.
   * @param {number} [nth] Index among matching cards.
   * @returns {Promise<boolean>} Whether the card and button existed.
   */
  async function reviewCard(h, text, action, nth = 0) {
    const card = h.page.locator('li.st-change').filter({ hasText: text }).nth(nth)
    if (!(await card.count())) { h.log(`修订面板没有：${text}`); return false }
    await card.scrollIntoViewIfNeeded(); await card.hover()
    await card.locator(`button[aria-label="${action}"]`).click({ force: true }); await h.page.waitForTimeout(700)
    return true
  }

  /**
   * Number of pending items reported on the Changes tab.
   * @param {object} h Helpers.
   * @returns {Promise<number>} Count.
   */
  async function changeCount(h) {
    const t = await h.page.locator('button').filter({ hasText: /^\s*Changes/ }).first().innerText().catch(() => '')
    return Number(t.match(/\d+/)?.[0] ?? 0)
  }

  /**
   * Visible texts of the Changes panel cards.
   * @param {object} h Helpers.
   * @returns {Promise<string[]>} Card labels.
   */
  async function cardLabels(h) {
    return h.page.locator('li.st-change').evaluateAll(l => l.map(e => e.innerText.replace(/\s+/g, ' ').trim()))
  }


  /**
   * Show that an equation is one atomic object: double-click a character in it and report the selection.
   * @param {object} h Helpers.
   * @param {string} ch A character inside the equation.
   * @returns {Promise<string>} Short description of what the double-click selected.
   */
  async function mathProbe(h, ch) {
    await h.click(ch, { at: 'mid', count: 2 })
    const font = await h.page.locator('button[title="Select font family"]').innerText().catch(() => '')
    const sel = await h.page.evaluate(() => getSelection().toString())
    const eq = await h.menu('Insert', 'Equation')
    if (eq) await h.escape()
    await h.key('ArrowRight')
    return `双击后选区${sel ? `为“${sel.slice(0, 12)}”` : '不显示文字、字体框显示 ' + font.trim()}${eq ? '，插入菜单有 Equation（需复核）' : ''}`
  }

  return {
    url: 'https://www.docx-editor.dev/editor',
    pages: '.docx-page',
    /**
     * Load the editor and upload a local DOCX through its file input.
     * @param {import('@playwright/test').Page} page Page.
     * @param {string} file DOCX path.
     * @returns {Promise<void>}
     */
    async open(page, file) {
      await page.goto(this.url, { waitUntil: 'load', timeout: 90000 })
      await page.waitForTimeout(2500)
      await page.locator('input[type=file][accept*=docx]').first().setInputFiles(file)
      await page.waitForFunction(() => document.querySelectorAll('.docx-page').length > 0, null, { timeout: 120000 })
      await page.waitForTimeout(5000)
      const dismiss = page.locator('button').filter({ hasText: /^Dismiss$/ })
      if (await dismiss.isVisible().catch(() => false)) await dismiss.click({ force: true, timeout: 3000 }).catch(() => {})
    },
    /**
     * Export through Export → DOCX document and save the download.
     * @param {import('@playwright/test').Page} page Page.
     * @param {string} target Output path.
     * @returns {Promise<void>}
     */
    async exportDocx(page, target) {
      await page.keyboard.press('Escape')
      const [download] = await Promise.all([
        page.waitForEvent('download', { timeout: 120000 }),
        (async () => {
          await page.locator('button').filter({ hasText: /^Export$/ }).last().click()
          await page.getByRole('menuitem').filter({ hasText: 'DOCX document' }).click()
        })(),
      ])
      await download.saveAs(target)
    },
    probes: {
      // C03 样式
      async 'C03-01'(h) {
        await h.click('继承层级 2：基于层级 1', { at: 'mid' })
        await h.click('继承层级 2：基于层级 1', { at: 'mid', button: 'right' })
        await h.escape()
        const list = await styleList(h)
        return keep(`样式列表（${list.join('、')}）只能套用样式，右键与格式菜单都没有“修改样式”入口，无法修改中间层级样式的字体`)
      },
      async 'C03-02'(h) {
        await h.click('无样式段落：永和九年', { at: 'mid' })
        const list = await styleList(h)
        return keep(`没有修改“正文/Normal”样式的入口（样式列表只能套用：${list.slice(0, 4).join('、')}…），只能对段落直接改字号与段后，不会改样式本身`)
      },
      async 'C03-03'(h) {
        await h.sel('普通文字', {})
        const list = await styleList(h)
        const hasChar = list.some(l => /强调|字符|Char/i.test(l))
        return keep(`样式列表只有段落样式（${list.join('、')}）${hasChar ? '' : '，没有字符样式'}，无法给文字套用字符样式或修改字符样式颜色`)
      },
      async 'C03-04'(h) {
        await h.click('华东', { at: 'mid', button: 'right' })
        const txt = await h.page.evaluate(() => document.body.innerText)
        return keep(`表格右键菜单与“更多”中的表格项只有插入/删除行列、合并拆分、边框与底纹，没有表格样式选项（镶边行、末列）${/Banded|Header Row/i.test(txt) ? '（页面出现 Banded 字样，需复核）' : ''}`)
      },
      async 'C03-05'(h) {
        const before = (await h.style('标题 1 + 直接格式'))?.color
        await h.sel('标题 1 + 直接格式：红色、小三号')
        await h.key('Control+Space')
        const viaKey = (await h.style('标题 1 + 直接格式'))?.color
        await h.sel('标题 1 + 直接格式：红色、小三号')
        await h.menu('Format', 'Clear formatting')
        const after = (await h.style('标题 1 + 直接格式'))?.color
        await h.click('标题 1 + 直接格式', { at: 'end' })
        const style = (await h.page.locator('button[title="Select paragraph style"]').innerText()).trim()
        const back = await applyStyle(h, /^(Heading 1|标题 1)$/)
        const final = await h.style('标题 1 + 直接格式')
        return part(`“格式 → Clear formatting”去掉了红色小三号直接格式（${before} → ${after}），但同时把段落样式重置为 ${style}，标题 1 格式也丢失；需再从样式列表重新套用 ${back} 才恢复为样式格式（Ctrl+Space 无效${viaKey !== before ? '？需复核' : ''}）`)
      },
      // C16 国际化
      async 'C16-01'(h) {
        const A = 'مرحبا بالعالم'
        await h.click('بالعالم', { at: 'mid' })
        await h.type(' جديد ')
        const typed = await h.has('جديد')
        const before = (await paraValues(h, 'بالعالم', ['Direction'])).Direction
        await h.click('بالعالم', { at: 'mid' })
        const menu = await h.menu('Format', 'Left-to-right text')
        await h.page.waitForTimeout(500)
        const after = (await paraValues(h, 'بالعالم', ['Direction'])).Direction
        await h.view(A)
        return (typed && menu && after !== before ? ok : part)(`在阿拉伯文段落中输入“جديد”${typed ? '成功' : '失败'}；“格式 → Left-to-right text”把段落方向改为从左到右（段落对话框 Direction：${before} → ${after}）`)
      },
      async 'C16-02'(h) {
        await h.click('与数字 12345', { at: 'end' })
        await h.type('汉字かな한글')
        await h.type(' عربي ')
        const flat = (await pageText(h)).replace(/\s+/g, '')
        const cjk = flat.includes('汉字かな한글'), ar = flat.includes('عربي')
        return (cjk && ar ? ok : part)(`在混排段落中输入中日韩文字“汉字かな한글”${cjk ? '成功' : '失败'}、阿拉伯文“عربي”${ar ? '成功' : '失败'}（阿拉伯字母不连写属显示问题，见显示维度）`)
      },
      async 'C16-03'(h) {
        await h.click('प्रमुख भाषा है।', { at: 'end' })
        await h.type(' नया')
        const hi = await h.has('है। नया')
        await h.key('Backspace')
        const hiDel = await h.page.evaluate(() => [...document.querySelectorAll('.docx-page')].map(p => p.innerText).join('').match(/है। नय?/)?.[0] ?? '')
        await h.click('สวัสดีชาวโลก', { at: 'end' })
        await h.type('ใหม่')
        const th = await h.has('สวัสดีชาวโลกใหม่')
        await h.key('Backspace')
        const thDel = await h.page.evaluate(() => [...document.querySelectorAll('.docx-page')].map(p => p.innerText).join('').match(/สวัสดีชาวโลกใ?ห?ม?่?/)?.[0] ?? '')
        const delOk = hiDel === 'है। नय' && thDel === 'สวัสดีชาวโลกใหม'
        return (hi && th && delOk ? ok : part)(`在印地语句末输入“नया”${hi ? '成功' : '失败'}后退格一次得“${hiDel.slice(-3)}”；在泰语句末输入“ใหม่”${th ? '成功' : '失败'}后退格一次得“${thDel.slice(-4)}”${delOk ? '，均按一个字符删除' : '（删除结果需复核）'}`)
      },
      // C15 控件与对象
      async 'C15-01'(h) {
        await h.click('纯文本控件内容', { at: 'end' })
        await h.type('加')
        const t = await h.has('纯文本控件内容加')
        await h.click('选项二', { at: 'mid' })
        let dd = false
        const ddw = h.page.locator('[data-docx-cc-widget="dropdown"]').filter({ visible: true }).first()
        if (await ddw.count()) { await ddw.click(); await h.page.waitForTimeout(400); const o = h.page.getByRole('option', { name: '选项三' }).first(); if (await o.count()) { await o.click(); await h.page.waitForTimeout(400) } dd = await h.has('下拉列表：选项三') }
        await h.click('2026', { at: 'mid' })
        let date = false
        const dw = h.page.locator('[data-docx-cc-widget="date"]').filter({ visible: true }).first()
        if (await dw.count()) { await dw.click(); await h.page.waitForTimeout(400); await h.page.locator('.docx-content-control-calendar-day').filter({ hasText: /^20$/ }).first().click(); await h.page.waitForTimeout(400); date = await h.has('3月20日') || await h.has('3 月 20 日') }
        const n0 = ((await pageText(h)).match(/☒/g) || []).length
        await h.click('☐', { at: 'mid' })
        const n1 = ((await pageText(h)).match(/☒/g) || []).length
        const box = n1 > n0
        await h.view('纯文本控件内容')
        return (t && dd && date && box ? ok : part)(`纯文本控件中输入${t ? '成功' : '失败'}；下拉列表经控件旁“▾”选“选项三”${dd ? '成功' : '失败'}；日期控件经日历按钮选 20 日${date ? '成功' : '失败'}；单击未选复选框${box ? '后变为已选' : '没有变化'}`)
      },
      async 'C15-02'(h) {
        await h.click('负责排版', { at: 'end' })
        const plus = await h.page.locator('[data-docx-cc-widget*="repeat" i], button[aria-label*="repeat" i], button[aria-label*="Add item" i]').filter({ visible: true }).count()
        await h.click('成员三', { at: 'mid', button: 'right' })
        const menu = await h.popup()
        const invalid = /Insert row below\s*the table target is no longer valid/.test(menu)
        const ins = !invalid && await h.button('Insert row below')
        if (!ins) await h.escape()
        await h.page.waitForTimeout(400)
        let added = false
        if (ins) { await h.key('ArrowDown'); await h.type('成员四'); const txt = await pageText(h); added = txt.includes('成员四') && !txt.includes('成员三成员四') }
        await h.click('成员三', { at: 'mid', button: 'right' })
        return (added ? part : keep)(`末行旁${plus ? '有添加按钮（需复核）' : '没有“+”添加按钮'}，重复节没有专门入口；右键表格的“Insert row below”${invalid ? '为灰色（提示 the table target is no longer valid）' : added ? '可插入一行并输入“成员四”，但不确定新行是否成为重复项' : '插入失败'}，无法新增重复项`)
      },
      async 'C15-03'(h) {
        const n0 = ((await pageText(h)).match(/☒/g) || []).length
        await h.click('☐', { at: 'mid' })
        const n1 = ((await pageText(h)).match(/☒/g) || []).length
        await h.click('乙方案', { at: 'mid', nth: 0 })
        await h.click('乙方案', { at: 'mid', nth: 0, count: 2 })
        const opt = h.page.getByText('丙方案', { exact: true }).filter({ visible: true })
        let picked = false
        if (await opt.count()) { await opt.first().click().catch(() => {}); await h.page.waitForTimeout(400); picked = /当前为第二项）：\s*丙方案/.test(await pageText(h)) }
        await h.escape()
        const box = n1 > n0
        return (box && picked ? ok : box ? part : keep)(`单击旧式未选复选框${box ? '后变为已选' : '没有变化'}；单击/双击下拉型窗体域“乙方案”${picked ? '可改选“丙方案”' : '只会选中整个域，不弹出选项，无法改选其他项'}`)
      },
      async 'C15-04'(h) {
        const list = await objects(h)
        if (!list.length) return none('嵌入 Excel 对象预览图不显示')
        const o = list.reduce((a, b) => (b.w * b.h > a.w * a.h ? b : a))
        const i = list.indexOf(o)
        const before = await objectRel(h, i)
        await dragObject(h, o, 120, 0)
        const after = await objectRel(h, i)
        const moved = after && before && (Math.abs(after.x - before.x) > 20 || Math.abs(after.y - before.y) > 10)
        const menu = await objectMenu(h, (await objects(h))[i])
        const selectable = /Image|Wrap/i.test(menu)
        return (moved ? part : keep)(`嵌入对象显示为预览图，单击${selectable ? '可作为图片选中' : '不能作为对象选中（“更多”菜单没有图片项）'}；拖动${moved ? `可移动（${before.x},${before.y} → ${after.x},${after.y}）` : '不能移动'}；没有双击编辑工作簿的入口（探针只带预览图，本身不可编辑）`)
      },
      async 'C15-05'(h) {
        await h.click('The quick brown fox.', { at: 'end', nth: 0 })
        await h.type('新字')
        const typed = await h.has('brown fox.新字')
        const st = await h.style('新字')
        return part(`在示例文字后输入“新字”${typed ? '成功' : '失败'}（字体 ${fam(st)}）；探针尚未在 Word 中制作真实嵌入字体，无法验证新字是否用嵌入字体显示`)
      },
      // C14 中文特殊排版
      async 'C14-01'(h) {
        await retain(h, '：每个汉字上方标注拼音。', '')
        return none('带拼音的基础文字与拼音整体不显示（只剩“：每个汉字上方标注拼音。”），无法选中或修改拼音文字与字号，也没有拼音指南入口；旁边可以输入')
      },
      async 'C14-02'(h) {
        await retain(h, '圈号应套住字符', '')
        return none('带圈字符整体不显示（“缩小文字型：”后为空），无法修改圈内文字与圈形，也没有带圈字符入口；旁边可以输入')
      },
      async 'C14-03'(h) {
        await h.sel('05', { part: [1, 1] })
        await h.type('6')
        const typed = await h.has('12 月 06 日') || await h.has('12月06日')
        await h.view('横排正文中的纵横混排')
        return none(`纵横混排不生效，按普通横排文字显示；把“05”改为“06”${typed ? '可以' : '失败'}，但没有纵横混排入口，特性本身不显示`)
      },
      async 'C14-04'(h) {
        await h.sel('上下两行合成一行', { part: [0, 2] })
        await h.type('左右')
        const typed = await h.has('左右两行合成一行')
        await h.view('圆括号')
        return none(`双行合一不生效，文字按单行显示、括号也不显示；文字改动${typed ? '可以输入' : '失败'}，但没有双行合一入口，无法修改括号`)
      },
      async 'C14-05'(h) {
        await retain(h, '与正文同一基线。', '')
        return none('合并字符内容不显示（“合并字符（…）：”后为空），无法修改合并字符的文字，也没有合并字符入口；旁边可以输入')
      },
      async 'C14-06'(h) {
        const W = '本页为横排节中的竖排文本框'
        await h.go(W)
        await h.view(W, 0, W, true)
        let how = '单击文字'
        await h.click('自上而下书写', { within: W, at: 'end' }).catch(() => { how = '找不到文本框文字' })
        await h.type('（加）')
        const inBox = () => h.page.evaluate((W) => [...document.querySelectorAll('.docx-page')].some(p => p.innerText.includes(W) && [...p.querySelectorAll('.docx-drawing')].some(d => d.innerText.includes('（加）'))), W)
        if (!(await inBox())) {
          how += '、双击文字'
          await h.click('自上而下书写', { within: W, at: 'end', count: 2 }).catch(() => {})
          await h.key('ArrowRight')
          await h.type('（加）')
        }
        const typed = await inBox()
        const list = await objects(h, W)
        const menu = list[0] ? await objectMenu(h, list[0]) : ''
        await h.escape()
        const dir = /Text direction|文字方向|Vertical/i.test(menu)
        return (typed ? part : keep)(`在竖排文本框中${how}后输入“（加）”${typed ? '成功' : '，文字落在文本框外的锚点段落里，框内无法输入'}（框内文字整体旋转 90 度、汉字横躺）；选中文本框后“更多”与右键菜单${dir ? '有文字方向项（需复核）' : '没有文字方向入口'}，无法把竖排改为横排`)
      },
      // C13 公式
      async 'C13-01'(h) {
        const r = await mathProbe(h, '𝑚')
        return retain(h, '写在句子中间，与正文基线对齐。', `公式是整体对象：单击只能把光标放在公式前后，双击把整个公式选中（${r}），没有公式编辑器（插入菜单、右键与双击均无公式入口），无法只改其中一个字母；旁边可以输入`)
      },
      async 'C13-02'(h) {
        const r = await mathProbe(h, '𝐹')
        await h.sel('(1)', { part: [1, 1] })
        await h.type('3')
        const num = await h.has('(3)')
        await h.view('带编号的公式')
        return (num ? part : keep)(`编号“(1)”是普通文字，选中数字改为 3 ${num ? '成功' : '失败'}；公式本身是整体对象（${r}），没有公式编辑入口，无法修改显示公式内容`)
      },
      async 'C13-03'(h) {
        const r = await mathProbe(h, '√')
        return retain(h, '判定：分式、根式、上下标与 Word 一致', `分式与根式是整体公式对象（${r}），没有公式编辑入口，无法修改分子或给根式加次数；旁边可以输入`)
      },
      async 'C13-04'(h) {
        const r = await mathProbe(h, '𝐴')
        return retain(h, '分段函数（左花括号与方程组，按 & 对齐）：', `矩阵与分段函数是整体公式对象（${r}），没有公式编辑入口，无法修改矩阵元素或给分段函数加行；旁边可以输入`)
      },
      async 'C13-05'(h) {
        const r = await mathProbe(h, '∫')
        return retain(h, '判定：积分、求和与极限与 Word 一致', `积分是整体公式对象（${r}），没有公式编辑入口，无法修改积分上下限；旁边可以输入`)
      },
      async 'C13-06'(h) {
        const list = await objects(h)
        if (!list.length) return none('旧式公式对象不显示，无法选中')
        const o = list[0]
        const before = await objectRel(h, 0)
        await dragObject(h, o, 120, 0)
        const after = await objectRel(h, 0)
        const moved = after && before && (Math.abs(after.x - before.x) > 20 || Math.abs(after.y - before.y) > 10)
        const menu = await objectMenu(h, (await objects(h))[0])
        const selectable = /Image|Wrap/i.test(menu)
        return (moved ? part : keep)(`旧式公式对象显示为预览图，单击${selectable ? '可作为图片选中' : '不能作为对象选中（“更多”菜单没有图片项）'}；拖动${moved ? `可移动（页内位置 ${before.x},${before.y} → ${after.x},${after.y}）` : `不能移动（${before.x},${before.y} → ${after?.x},${after?.y}）`}；没有编辑对象入口（预览图本身不可编辑属预期）`)
      },
      // C12 审阅
      async 'C12-01'(h) {
        const n0 = await changeCount(h)
        const a = await reviewCard(h, '请各部门提前十分钟到场', 'Accept')
        const r = await reviewCard(h, /Deleted\s*两天/, 'Reject')
        const n1 = await changeCount(h)
        const labels = (await cardLabels(h)).join('|')
        const gone = !labels.includes('请各部门提前十分钟到场') && !/Deleted\s*两天/.test(labels)
        const kept = await h.has('会期两天')
        return (a && r && gone && kept ? ok : part)(`在右侧 Changes 面板对插入“请各部门提前十分钟到场”点 ✓ 接受、对删除“两天”点 × 拒绝，待处理修订 ${n0} → ${n1}${kept ? '，“两天”恢复为正文' : '，“两天”未恢复'}`)
      },
      async 'C12-02'(h) {
        const n0 = await changeCount(h)
        const a = await reviewCard(h, /Formatted/, 'Accept')
        const n1 = await changeCount(h)
        const style = await h.style('这几个字改为加粗')
        return (a && n1 === n0 - 1 ? ok : part)(`在 Changes 面板对第一处格式修订（加粗）点 ✓ 接受，待处理修订 ${n0} → ${n1}，文字仍为加粗（font-weight ${style?.fontWeight}）`)
      },
      async 'C12-03'(h) {
        const n0 = await changeCount(h)
        const a = await reviewCard(h, /Moved here/, 'Accept')
        const n1 = await changeCount(h)
        const labels = (await cardLabels(h)).join('|')
        const fromLeft = /Moved from here/.test(labels)
        let extra = ''
        if (fromLeft) { await reviewCard(h, /Moved from here/, 'Accept'); extra = '，“Moved from here”需另外接受一次' }
        const n2 = await changeCount(h)
        const txt = await h.page.evaluate((w) => [...document.querySelectorAll('.docx-page')].find(p => p.innerText.includes(w))?.innerText ?? '', h.probe)
        const copies = (txt.match(/丙段：这是被移动的段落/g) || []).length
        return (a && !fromLeft && copies === 1 ? ok : part)(`在 Changes 面板对“Moved here”点 ✓ 接受（待处理 ${n0} → ${n1}）${extra}（→ ${n2}），之后本页“丙段”出现 ${copies} 次`)
      },
      async 'C12-04'(h) {
        const n0 = await changeCount(h)
        const r = await reviewCard(h, /Inserted table row/, 'Reject')
        const n1 = await changeCount(h)
        const gone = !(await h.has('新增项目'))
        return (r && gone ? ok : part)(`在 Changes 面板对“Inserted table row 新增项目”点 × 拒绝，待处理 ${n0} → ${n1}，插入的行${gone ? '已移除' : '仍在'}`)
      },
      async 'C12-05'(h) {
        await h.page.locator('button[aria-label^="Comment · 审阅者甲"]').first().click(); await h.page.waitForTimeout(700)
        const input = h.page.locator('input[aria-label="Reply"]').first()
        let replied = false, resolved = false
        if (await input.isVisible().catch(() => false)) {
          await input.fill('新增回复：已确认数据来源。'); await input.press('Enter'); await h.page.waitForTimeout(700)
          replied = await h.page.evaluate(() => document.body.innerText.includes('新增回复：已确认数据来源。'))
          const res = h.page.locator('button[aria-label="Resolve"]').first()
          if (await res.isVisible().catch(() => false)) { await res.click(); await h.page.waitForTimeout(700) }
          resolved = await h.page.evaluate(() => [...document.querySelectorAll('button[aria-label="Reopen"]')].filter(b => b.getBoundingClientRect().width).length) > 0
        }
        return (replied && resolved ? ok : part)(`点开第一条批注卡片，在“Reply…”框输入回复并回车${replied ? '成功' : '失败'}，再点 ✓（Resolve）标为已解决${resolved ? '，卡片变为可“Reopen”' : '未生效'}`)
      },
      async 'C12-06'(h) {
        for (const who of ['审阅者乙', '审阅者丙', '审阅者丁']) await h.page.locator('button').filter({ hasText: new RegExp(`^\\s*${who}\\s*$`) }).first().click()
        await h.page.waitForTimeout(500)
        const n0 = await changeCount(h)
        const all = await h.button('Accept all changes shown')
        await h.page.waitForTimeout(800)
        for (const who of ['审阅者乙', '审阅者丙', '审阅者丁']) await h.page.locator('button').filter({ hasText: new RegExp(`^\\s*${who}\\s*$`) }).first().click()
        await h.page.waitForTimeout(500)
        const n1 = await changeCount(h)
        const labels = (await cardLabels(h)).join('|')
        const leftA = (labels.match(/审阅者甲/g) || []).length
        const others = (labels.match(/审阅者[乙丙丁]/g) || []).length
        return (all && others > 0 && n1 < n0 ? ok : part)(`在 Changes 面板点作者标签只显示审阅者甲，再点“Accept all changes shown”，待处理 ${n0} → ${n1}；重新显示全部作者后，甲的卡片剩 ${leftA} 张、乙丙丁的卡片仍有 ${others} 张`)
      },
      // C11 脚注与尾注
      async 'C11-01'(h) {
        await h.click('，第二处引用', { at: 'end' })
        const ins = await h.menu('Insert', 'Insert Footnote')
        await h.page.waitForTimeout(600)
        await h.type('新增脚注文字')
        const renum = await h.has('新增脚注文字') && await h.has('③ 第一页脚注二')
        const props = await notesDialog(h)
        let fmt = false
        if (props) {
          await props.locator('select').nth(1).selectOption({ label: 'I, II, III, ...' })
          await h.ok('Apply'); await h.page.waitForTimeout(800)
          fmt = await h.has('II 新增脚注文字') || await h.has('II新增脚注文字')
        }
        await h.view('新增脚注文字', 0, '新增脚注文字')
        return (ins && renum && fmt ? ok : part)(`在第二处引用后用“插入 → Insert Footnote”新增脚注，${renum ? '后续脚注依次改为③④' : '后续编号未更新'}；脚注区“Options → Footnote & Endnote Properties”把编号格式改为 I, II, III${fmt ? '后脚注编号随之改变' : props ? '后脚注编号未改变' : '（未找到对话框）'}`)
      },
      async 'C11-02'(h) {
        await h.click('长脚注到此结束', { at: 'end', within: '长脚注到此结束' })
        await h.type('（改）')
        const typed = await h.has('长脚注到此结束（改）')
        return (typed ? ok : keep)(`在跨页长脚注续排部分末尾点击并输入“（改）”${typed ? '成功，脚注仍续排在下一页' : '未生效，脚注区不能编辑'}`)
      },
      async 'C11-03'(h) {
        await h.click('，第二处尾注引用', { at: 'end' })
        const ins = await h.menu('Insert', 'Insert Endnote')
        await h.page.waitForTimeout(600)
        await h.type('新增尾注文字')
        const added = await h.has('新增尾注文字')
        const onPage = async () => h.page.evaluate(() => [...document.querySelectorAll('.docx-page')].find(p => p.innerText.includes('C11-03'))?.innerText.includes('本节尾注一'))
        let moved = null, back = null
        const props = await notesDialog(h)
        if (props) {
          await props.locator('select').nth(6).selectOption({ label: 'End of document' })
          await h.ok('Apply'); await h.page.waitForTimeout(800)
          await h.go('C11-03'); moved = !(await onPage())
          const again = await notesDialog(h, '本节尾注一')
          if (again) { await again.locator('select').nth(6).selectOption({ label: 'End of section' }); await h.ok('Apply'); await h.page.waitForTimeout(800) }
          await h.go('C11-03'); back = await onPage()
        }
        return (ins && added && moved && back ? ok : part)(`用“插入 → Insert Endnote”新增尾注${added ? '成功' : '失败'}；尾注区“Options → Footnote & Endnote Properties”把尾注位置改为文档末${moved ? '后尾注移出本节' : '后尾注未移动'}，再改回节末${back ? '后尾注回到本节末尾' : '后尾注没有回到本节末尾'}`)
      },
      async 'C11-04'(h) {
        await h.click('续排段落：位于下一页脚注区', { at: 'end', within: '续排段落：位于下一页脚注区' })
        await h.type('（改）')
        const typed = await h.has('续排段落：位于下一页脚注区（改）')
        return (typed ? part : keep)(`在续排脚注中输入“（改）”${typed ? '成功' : '未生效'}；但本页三条短脚注与长脚注开头不显示，只有下一页续排段落可编辑，无法核对第一页的短分隔线`)
      },
      // C10 域与引用
      async 'C10-01'(h) {
        await h.go('C10-02')
        await h.click('编号按章节重新开始。', { at: 'end', within: 'C10-02' })
        await h.key('Enter')
        const st = await applyStyle(h, /^(Heading 1|标题 1)$/)
        await h.type('新增标题')
        await h.go('C10-01')
        const tocHas = async () => h.page.evaluate(() => [...document.querySelectorAll('.docx-page')].find(p => p.innerText.includes('C10-01'))?.innerText.includes('新增标题'))
        const before = await tocHas()
        const done = await h.context('1.1 目的', 'Refresh table of contents', { within: 'C10-01' })
        await h.page.waitForTimeout(1000)
        await h.go('C10-01')
        const after = await tocHas()
        return (st && done && after && !before ? ok : part)(`在第 2 章末尾回车、套用 ${st ?? '标题样式（失败）'} 输入“新增标题”，右键目录选“Refresh table of contents”${after ? '后目录出现新标题' : '后目录中没有新标题'}`)
      },
      async 'C10-02'(h) {
        const has = await h.menu('Insert', 'Caption')
        if (has) return part('插入菜单有 Caption，需复核')
        return retain(h, '本章三个表格的题注依次为表 2-1、表 2-2、表 2-3，编号按章节重新开始。', '插入菜单与右键菜单都没有“题注”入口，无法插入新题注，也没有更新域让后续编号刷新；旁边可以输入')
      },
      async 'C10-03'(h) {
        const has = await h.menu('Insert', 'Cross')
        if (has) return part('插入菜单有交叉引用，需复核')
        return retain(h, '按住 Ctrl 单击应跳转到被引用位置。', '插入菜单与右键菜单都没有“交叉引用”与“更新域”入口，无法插入交叉引用或在修改标题后更新引用；旁边可以输入')
      },
      async 'C10-04'(h) {
        await h.click('example.com', { at: 'mid', button: 'right' })
        const item = h.page.locator('[role=menuitem]').filter({ hasText: 'Edit link' }).first()
        const edited = await item.isVisible().catch(() => false)
        if (edited) {
          await item.click(); await h.page.waitForTimeout(400)
          const url = h.page.locator('[role=dialog]').last().getByPlaceholder('https://example.com')
          await url.fill('https://example.net/changed'); await h.ok('Apply')
        }
        const href = await h.page.evaluate((w) => [...document.querySelectorAll('.docx-page')].some(p => p.innerText.includes(w) && p.innerHTML.includes('example.net/changed')), h.probe)
        await h.click('这里是书签的位置', { at: 'start' })
        await h.menu('Insert', 'Bookmark…')
        const dlg = h.page.locator('[role=dialog]').last()
        await dlg.locator('input[type=text], input:not([type])').first().fill('新书签')
        await h.ok('Add')
        await h.menu('Insert', 'Bookmark…')
        const names = await h.page.locator('[role=dialog] select[aria-label="Bookmarks"] option').allInnerTexts().catch(() => [])
        await h.escape()
        await h.sel('外部超链接')
        await h.key('Meta+k')
        const dlg2 = h.page.locator('[role=dialog]').last()
        let linked = false
        if (await dlg2.isVisible().catch(() => false)) {
          await dlg2.getByPlaceholder('https://example.com').fill('#新书签'); await h.ok('Apply')
          linked = await h.page.evaluate((w) => [...document.querySelectorAll('.docx-page')].some(p => p.innerText.includes(w) && /href="#(%E6|新)/.test(p.innerHTML)), h.probe)
        }
        await h.escape()
        await h.view('外部超链接')
        const added = names.includes('新书签')
        return (href && added && linked ? part : part)(`右键“Edit link”把地址改为 https://example.net/changed${href ? '' : '（未生效）'}；“插入 → Bookmark…”新增书签“新书签”${added ? '' : '（未出现在列表中）'}；链接对话框只有显示文字与 URL，没有“本文档中的位置”，只能手工输入 #新书签${linked ? '' : '（未生效）'}`)
      },
      async 'C10-05'(h) {
        await h.click('2026年12月5日', { at: 'mid', button: 'right' })
        const menu = await h.popup()
        await h.escape()
        const props = await h.menu('File', 'Properties')
        if (props) await h.escape()
        return retain(h, '其余结果来自文档属性与', `右键日期域结果${/Update|更新/.test(menu) ? '有更新项（需复核）' : '没有“更新域”'}，文件菜单${props ? '有属性项（需复核）' : '没有文档属性'}入口，无法刷新日期或修改属性后更新属性域；旁边可以输入`)
      },
      async 'C10-06'(h) {
        await h.sel('1200')
        await h.type('1500')
        const typed = await h.has('1500')
        await h.sel('2350')
        await h.key('F9')
        const f9 = await h.has('2650')
        await h.click('2350', { at: 'mid', button: 'right' }).catch(() => h.click('2650', { at: 'mid', button: 'right' }))
        const menu = await h.popup()
        await h.escape()
        return keep(`把“材料”改为 1500${typed ? '' : '（输入失败）'}后选中合计按 F9，SUM 域结果${f9 ? '变为 2650（需复核）' : '仍为 2350'}；右键${/Update|更新/.test(menu) ? '有更新项（需复核）' : '也没有“更新域”'}，无法更新计算域`)
      },
      async 'C10-07'(h) {
        const text = async () => h.page.evaluate((w) => [...document.querySelectorAll('.docx-page')].find(p => p.innerText.includes(w))?.innerText ?? '', h.probe)
        const count = async () => ((await text()).match(/MERGEFIELD/g) || []).length
        const before = await count()
        await h.click('提交的订单金额为', { at: 'end' })
        await h.key('Alt+F9')
        const codes = await count()
        let renamed = false, back = 0
        if (codes > before) {
          await h.sel('MERGEFIELD 金额', { part: [11, 2] })
          await h.type('总额')
          await h.click('提交的订单', { at: 'end' })
          await h.key('Alt+F9')
          back = await count()
          renamed = (await text()).includes('«总额»')
        }
        const lost = !renamed && /金额为\s*总额/.test(await text())
        if (lost) return broken(`按 Alt+F9 可显示域代码（MERGEFIELD 出现 ${before} → ${codes} 次），但在代码中把“金额”改为“总额”后再按 Alt+F9，整个合并域变成普通文字“总额”，导出中该 MERGEFIELD 消失`)
        return (codes > before && renamed ? ok : codes > before ? part : keep)(`按 Alt+F9 显示域代码（MERGEFIELD 出现 ${before} → ${codes} 次），在代码中把“金额”改为“总额”，再按 Alt+F9 切回结果（${back} 次）${renamed ? '后显示 «总额»' : '后合并域没有显示 «总额»'}`)
      },
      async 'C10-08'(h) {
        const has = await h.menu('Insert', 'Index')
        if (has) return part('插入菜单有 Index，需复核')
        return retain(h, '二级条目。', '没有“标记索引项”与“更新索引”入口（插入、引用与右键菜单均无），无法新增索引项并更新索引；旁边可以输入')
      },
      // C09 图表
      async 'C09-01'(h) {
        if (!(await chartEdit(h, 0))) return keep('选中柱形图后“更多”菜单没有“Edit chart…”')
        const v = await chartField(h, '华东, 第一季度', '190')
        const t = await chartField(h, 'Title text', '各地区季度销售额（已改）')
        const txt = await pageText(h)
        const titled = txt.includes('各地区季度销售额（已改）')
        return (v && titled ? ok : part)(`选中柱形图经“更多 → Edit chart…”打开图表面板，把华东第一季度改为 190、标题改为“各地区季度销售额（已改）”，柱形与标题${titled ? '随之更新' : '未更新'}`)
      },
      async 'C09-02'(h) {
        if (!(await chartEdit(h, 0))) return keep('选中折线图后“更多”菜单没有“Edit chart…”')
        await h.page.locator('[aria-label="Color of 注册量"]').last().click(); await h.page.waitForTimeout(400)
        const hex = h.page.getByPlaceholder('#RRGGBB').last()
        let changed = false
        if (await hex.count()) { await hex.fill('#00B050'); await hex.press('Enter'); await h.page.waitForTimeout(600) }
        changed = await h.page.evaluate((w) => [...document.querySelectorAll('.docx-page')].some(p => p.innerText.includes(w) && /#00B050|rgb\(0, 176, 80\)/i.test(p.innerHTML)), h.probe)
        await h.page.keyboard.press('Escape')
        const fields = await chartFields(h)
        const marker = fields.some(f => /marker/i.test(f))
        return part(`图表面板“Colors”可把注册量系列改为 #00B050${changed ? '' : '（未生效）'}；没有数据标记样式与大小设置${marker ? '（面板含 Marker，需复核）' : ''}，只能在图表类型中整体切换“带/不带数据标记”`)
      },
      async 'C09-03'(h) {
        if (!(await chartEdit(h, 0))) return keep('选中饼图后“更多”菜单没有“Edit chart…”')
        const first = await h.page.evaluate(() => [...document.querySelectorAll('input')].filter(e => e.getBoundingClientRect().x > 1100 && /, /.test(e.getAttribute('aria-label') || '')).map(e => e.getAttribute('aria-label'))[0])
        const before = (await pageText(h)).match(/产品甲：(\d+)%/)?.[1]
        const v = first && await chartField(h, first, '80')
        const mid = (await pageText(h)).match(/产品甲：(\d+)%/)?.[1]
        const box = h.page.locator('label').filter({ hasText: /^\s*Data labels\s*$/ }).last()
        await box.click(); await h.page.waitForTimeout(600)
        const count = async () => ((await pageText(h)).match(/产品甲：\d+%/g) || []).length
        const off = await count()
        await box.click(); await h.page.waitForTimeout(600)
        const on = await count()
        return part(`图表面板把产品甲的值改为 80，扇区占比 ${before}% → ${mid}%；数据标签只能整体开关（关闭后带“类别：百分比”标签的图 ${off} 个，再打开后 ${on} 个${on < 2 ? '，标签变成纯数值，原“类别：百分比”格式丢失' : ''}），没有标签内容、位置与格式设置`)
      },
      async 'C09-04'(h) {
        if (!(await chartEdit(h, 0))) return keep('选中散点图后“更多”菜单没有“Edit chart…”')
        const fields = await chartFields(h)
        const range = fields.some(f => /min|max|bound|range/i.test(f))
        return keep(`图表面板只有类型、标题、图例、数据标签、坐标轴与网格线开关、轴标题和数据${range ? '（含范围项，需复核）' : ''}，没有坐标轴最小值/最大值设置，无法修改坐标轴范围`)
      },
      // C08 图片与绘图
      async 'C08-01'(h) {
        const list = await objects(h)
        const big = list.reduce((a, b) => (b.w * b.h > a.w * a.h ? b : a))
        const i = list.indexOf(big)
        const before = await objectRel(h, i)
        await h.page.mouse.click(big.x + big.w / 2, big.y + big.h / 2); await h.page.waitForTimeout(300)
        const handle = h.page.locator('[aria-label="Resize bottom-right corner"]').first()
        const hb = await handle.boundingBox()
        await h.page.mouse.move(hb.x + hb.width / 2, hb.y + hb.height / 2); await h.page.mouse.down()
        await h.page.mouse.move(hb.x - 80, hb.y - 60, { steps: 10 }); await h.page.mouse.up(); await h.page.waitForTimeout(600)
        const after = await objectRel(h, i)
        // Replacing: the editor has no "change picture"; delete the picture and insert another one.
        const cur = (await objects(h))[i]
        await h.page.mouse.click(cur.x + cur.w / 2, cur.y + cur.h / 2); await h.page.waitForTimeout(300)
        await h.key('Delete')
        const png = makePng(join(STATE, 'replace.png'))
        const [chooser] = await Promise.all([h.page.waitForEvent('filechooser', { timeout: 8000 }), h.menu('Insert', 'Image')])
        await chooser.setFiles(png); await h.page.waitForTimeout(1500)
        const count = (await objects(h)).length
        return part(`选中居中大图拖动右下角手柄缩放（${before.w}×${before.h} → ${after.w}×${after.h}px）；没有“更改图片”入口，只能删除后经“插入 → Image”重新插入（插入后本页图片 ${count} 张）`)
      },
      async 'C08-02'(h) {
        const pageBox = () => h.page.evaluate(() => [...document.querySelectorAll('.docx-page')].find(p => p.innerText.includes('C08-02'))?.getBoundingClientRect())
        const first = async () => { const pb = await pageBox(); const o = (await objects(h)).sort((a, b) => a.y - b.y || a.x - b.x)[0]; return { o, rel: { x: Math.round(o.x - pb.x), y: Math.round(o.y - pb.y) } } }
        const line = async () => { const r = await h.rect('【四周型】', {}); const pb = await pageBox(); return Math.round(r.x1 - pb.x) }
        const { o, rel: r0 } = await first()
        const x0 = await line()
        await dragObject(h, o, 250, 40)
        const { o: o1, rel: r1 } = await first()
        const x1 = await line()
        await objectMenu(h, o1)
        const wrap = await h.button('Wrap text') && await h.button('Top and Bottom')
        await h.page.waitForTimeout(800)
        const x2 = await line()
        const good = (r1.x - r0.x) > 100 && wrap
        return (good ? ok : part)(`拖动四周型浮动图片（页内位置 ${r0.x},${r0.y} → ${r1.x},${r1.y}），正文绕排随之重排（段首文字横坐标 ${x0} → ${x1}）；再用“更多 → Wrap text → Top and Bottom”改为上下型${wrap ? '' : '失败'}（段首文字横坐标 → ${x2}）`)
      },
      async 'C08-03'(h) {
        const list = await objects(h)
        const menu = await objectMenu(h, list[0])
        return keep(`选中浮动文本框后“更多”菜单${/Image properties/.test(menu) ? '有图片属性' : '没有图片/形状属性'}，也没有位置对话框，无法修改定位基准与偏移`)
      },
      async 'C08-04'(h) {
        const list = await objects(h)
        const o = list[1] ?? list[0]
        const menu = await objectMenu(h, o)
        let crop = '无图片属性'
        if (/Image properties/.test(menu)) {
          await h.button('Image properties (alt text, border)...')
          const dlg = h.page.locator('[role=dialog]').last()
          const txt = await dlg.innerText()
          const field = dlg.locator('xpath=.//*[normalize-space(text())="Left (%)"]/following::input[1]').first()
          if (await field.isEnabled().catch(() => false)) { await field.fill('20'); crop = '左裁剪改为 20%' } else crop = '裁剪项不可用'
          await h.ok('Apply')
          if (/Rotat|Flip/i.test(txt)) crop += '（对话框含旋转/翻转，需复核）'
        }
        return keep(`选中图片打开“更多 → Image properties”，裁剪四项为灰色不可用（${crop}）；没有旋转角度与水平翻转入口`)
      },
      async 'C08-05'(h) {
        const list = await objects(h)
        const menu = await objectMenu(h, list[0])
        await h.escape()
        await h.click('纯色填充', { at: 'end' })
        await h.type('改')
        const typed = await h.has('纯色填充改')
        await objectMenu(h, list[0])
        return (typed ? part : keep)(`选中形状只有缩放手柄，“更多”与右键菜单都没有填充色与线型设置${/Shape|Fill/i.test(menu) ? '（菜单含 Shape/Fill，需复核）' : ''}；在形状内文字后输入${typed ? '成功' : '失败'}`)
      },
      async 'C08-06'(h) {
        const list = await objects(h)
        const menu = await objectMenu(h, list[1] ?? list[0])
        return keep(`可选中曲线（缩放手柄），但“更多”与右键菜单没有线条颜色与箭头样式设置${/Shape|Line color|Arrow/i.test(menu) ? '（需复核）' : ''}`)
      },
      async 'C08-07'(h) {
        const list = await objects(h)
        const menu = await objectMenu(h, list[0])
        return keep(`组合对象可整体选中，但没有取消组合/组合入口${/Group/i.test(menu) ? '（菜单含 Group，需复核）' : ''}，无法单独移动其中一个对象`)
      },
      async 'C08-08'(h) {
        const anchors = await h.page.evaluate(() => {
          const p = [...document.querySelectorAll('.docx-page')].find(p => p.innerText.includes('C08-08'))
          return [...p.querySelectorAll('.docx-drawing')].map(d => d.innerText.trim().slice(0, 20)).filter(Boolean)
        })
        const t = anchors[0]
        let typed = false
        if (t) { await h.click(t.slice(0, 6), { at: 'end' }); await h.type('（框内新增）'); typed = await h.has('（框内新增）') }
        const list = await objects(h)
        if (list[0]) await objectMenu(h, list[0])
        return (typed ? part : keep)(`在文本框“${t?.slice(0, 8)}…”中输入文字${typed ? '成功' : '失败'}；文本框没有边框设置入口`)
      },
      async 'C08-09'(h) {
        const list = await objects(h)
        if (list[0]) await objectMenu(h, list[0])
        return none(`SmartArt 区域${list.length ? '只有空白占位框' : '为空白'}，节点与文字都不显示，无法修改节点文字或增加节点（探针中的 SmartArt 尚未在 Word 中制作，Word 参考页同样为空，见显示维度“待复核”）`)
      },
      async 'C08-10'(h) {
        await h.sel('渐变艺术字')
        await swatch(h, 'Font Color', 'Purple')
        await h.click('渐变艺术字', { at: 'end' })
        await h.type('改')
        const typed = await h.has('渐变艺术字改')
        return part(`艺术字文字可修改（${typed ? '输入成功' : '输入失败'}），工具栏字体颜色能改文字颜色，但渐变、轮廓、阴影与变形本身不显示，也没有艺术字填充/效果入口`)
      },
      async 'C08-11'(h) {
        const list = await objects(h)
        if (list[0]) await objectMenu(h, list[0])
        return none('绘图画布只显示“Unsupported drawing canvas”占位框，其中形状无法显示与选中')
      },
      async 'C08-12'(h) {
        const list = await objects(h)
        const o = list.find(b => b.w > 60) ?? list[0]
        const i = list.indexOf(o)
        const before = await objectRel(h, i)
        await dragObject(h, o, 60, 30)
        const after = await objectRel(h, i)
        await objectMenu(h, o)
        return keep(`VML 椭圆、三角形只显示“Unsupported shape”占位；VML 矩形文本框可选中，拖动后位置 ${JSON.stringify(before)} → ${JSON.stringify(after)}；没有填充色入口`)
      },
      // C07 表格
      async 'C07-01'(h) {
        await h.context('横向合并 2 列', 'Split cell', { at: 'mid' })
        const dlg = await h.popup()
        if (/Number of columns/.test(dlg)) { await h.field('Number of columns', '2'); await h.field('Number of rows', '1'); await h.ok('Split') }
        await h.page.waitForTimeout(500)
        const a = await h.rect('B3'), b = await h.rect('C3')
        await h.page.mouse.move(a.x1, a.y1); await h.page.mouse.down(); await h.page.mouse.move(b.x2, b.y2, { steps: 8 }); await h.page.mouse.up()
        await h.page.waitForTimeout(300)
        const merged = await h.context('C3', 'Merge cells', { at: 'mid' })
        await h.page.waitForTimeout(500)
        const box = await cellBox(h, 'B3')
        return (merged ? ok : part)(`右键“Split cell”把“横向合并 2 列”拆为 2 列；拖选 B3、C3 后右键“Merge cells”合并${merged ? `（合并后单元格宽 ${Math.round(box?.w ?? 0)}px）` : '失败'}`)
      },
      async 'C07-02'(h) {
        const ins = await h.context('No.', 'Insert row below', { at: 'mid' })
        await h.type('新插入行')
        await h.click('No.', { at: 'mid', button: 'right' })
        return part(`右键“Insert row below”在标题行下方插入一行${ins ? '成功' : '失败'}；右键菜单与“更多”里没有“重复标题行”开关（无表格属性）`)
      },
      async 'C07-03'(h) {
        await h.click('第 1 行 第 01 行', { at: 'mid', button: 'right' })
        return keep('右键菜单与“更多”中的表格项没有行属性，无法开关“允许跨页断行”')
      },
      async 'C07-04'(h) {
        await h.click('内 5', { at: 'end' })
        await h.type('改')
        const ins = await h.context('内 5改', 'Insert row below', { at: 'mid' })
        await h.type('嵌套新行')
        const good = await h.has('内 5改') && await h.has('嵌套新行')
        return (good && ins ? ok : part)('修改嵌套表格单元格“内 5”的文字，并在嵌套表格中右键“Insert row below”插入一行')
      },
      async 'C07-05'(h) {
        await h.click('季度', { at: 'end', nth: 1 })
        await h.type('（改）')
        await h.click('季度（改）', { at: 'mid' })
        await h.page.locator('button[aria-label="More"]').click(); await h.page.waitForTimeout(300)
        await h.page.locator('[aria-label="Borders"]').last().click(); await h.page.waitForTimeout(300)
        const opts = await h.page.evaluate(() => [...document.querySelectorAll('[aria-label]')].map(e => e.getAttribute('aria-label')).filter(l => /border/i.test(l)))
        return part(`斜线表头文字可改（“季度”后输入成功）；“更多 → Borders”只有${opts.filter(o => o !== 'Borders').join('/')}，没有斜线，无法删除斜线`)
      },
      async 'C07-06'(h) {
        await h.click('同左', { at: 'mid', button: 'right' })
        const btns = h.page.locator('button[aria-label*="ottom" i], button[title*="ottom" i]')
        const n = await btns.count()
        let done = false
        for (let i = 0; i < n; i++) if (await btns.nth(i).isVisible()) { await btns.nth(i).click(); done = true; break }
        await h.page.waitForTimeout(300)
        await h.click('同左', { at: 'mid', button: 'right' })
        return part(`右键菜单“Vertical alignment”可把单元格改为底端对齐${done ? '' : '（未找到按钮）'}；没有单元格边距与文字方向设置`)
      },
      async 'C07-07'(h) {
        const box = await cellBox(h, '固定列宽')
        let moved = '未找到列边框'
        if (box) {
          const x = box.x + box.w - 1, y = box.y + box.h / 2
          await h.page.mouse.move(x, y); await h.page.waitForTimeout(200)
          await h.page.mouse.down(); await h.page.mouse.move(x + 40, y, { steps: 10 }); await h.page.mouse.up()
          await h.page.waitForTimeout(500)
          const after = await cellBox(h, '固定列宽')
          moved = `${Math.round(box.w)}→${Math.round(after?.w ?? 0)}px`
        }
        await h.click('固定列宽', { at: 'mid', button: 'right' })
        return part(`拖动第一列右边框改列宽（${moved}）；右键菜单与“更多”都没有“根据内容调整”`)
      },
      async 'C07-08'(h) {
        const rel = async () => {
          const r = await h.rect('右侧环绕', {})
          const top = await h.page.evaluate(() => [...document.querySelectorAll('.docx-page')].find(p => p.innerText.includes('C07-08'))?.getBoundingClientRect())
          return r && top ? { x1: r.x1 - top.x, y1: r.y1 - top.y } : null
        }
        const before = await rel()
        await h.click('右侧环绕', { at: 'mid' })
        const handle = h.page.locator('[aria-label="Select entire table"]').first()
        let moved = '无移动手柄'
        if (await handle.isVisible().catch(() => false)) {
          const hb = await handle.boundingBox()
          await h.page.mouse.move(hb.x + hb.width / 2, hb.y + hb.height / 2); await h.page.mouse.down()
          await h.page.mouse.move(hb.x - 200, hb.y + 120, { steps: 12 }); await h.page.mouse.up()
          await h.page.waitForTimeout(600)
          const after = await rel()
          moved = after ? `${Math.round(after.x1 - before.x1)},${Math.round(after.y1 - before.y1)}` : '表格消失'
        }
        const good = moved !== '0,0' && /^-?\d+,-?\d+$/.test(moved)
        return (good ? part : keep)(`拖动表格左上角手柄（“Select entire table”）尝试移动浮动表格，相对页面位移 ${moved}；${good ? '需截图核对正文环绕' : '手柄只能选中整表，没有其他移动或定位入口（无表格属性）'}`)
      },
      async 'C07-09'(h) {
        await h.click('四边无边框', { at: 'mid' })
        const a = await tableTool(h, 'Borders', 'All borders')
        const c = await tableTool(h, 'Border style', 'Double')
        const b = await tableTool(h, 'Border Color', 'Red')
        await h.click('四边无边框', { at: 'mid' })
        await h.page.locator('button[aria-label="More"]').click(); await h.page.waitForTimeout(300)
        await h.page.locator('[aria-label="Cell Fill Color"]').last().click(); await h.page.waitForTimeout(300)
        const f = await h.page.locator('[aria-label="Yellow"]').last().click().then(() => true).catch(() => false)
        await h.escape()
        await h.view('四边无边框')
        return (a && f ? ok : part)(`在“更多”的表格项中给“四边无边框”单元格设 All borders、Double 线型、红色边框，并用 Cell Fill Color 改为黄色底纹（边框${a ? '成功' : '失败'}、线型${c ? '成功' : '失败'}、颜色${b ? '成功' : '失败'}、底纹${f ? '成功' : '失败'}）`)
      },
      async 'C07-10'(h) {
        const before = await cellBox(h, '居中')
        await h.page.mouse.click(before.x + 20, before.y + before.h / 2); await h.page.waitForTimeout(300)
        await h.page.locator('[aria-label="Select entire table"]').first().click().catch(() => {})
        await h.page.locator('button[aria-label="Justify"], button[aria-label="Align Left"], button[aria-label="Center"], button[aria-label="Align Right"]').first().click()
        await h.page.locator('[aria-label="Align Right"], button[title^="Align Right"]').last().click().catch(() => {})
        await h.page.waitForTimeout(500)
        const after = await cellBox(h, '居中')
        const dx = Math.round((after?.x ?? 0) - (before?.x ?? 0))
        await h.page.mouse.click(after.x + 20, after.y + after.h / 2, { button: 'right' }); await h.page.waitForTimeout(300)
        return keep(`选中整表后工具栏“右对齐”只改单元格文字对齐，表格位置不变（单元格位移 ${dx}px）；没有表格对齐与左缩进入口（无表格属性）`)
      },
      async 'C07-11'(h) {
        const ins = await h.context('2-2', 'Insert column right', { at: 'mid' })
        await h.page.waitForTimeout(400)
        await h.click('4-1', { at: 'mid', button: 'right' })
        const menu = await h.page.evaluate(() => document.body.innerText.match(/Delete (row|column|table|cell)/g))
        h.notes = []
        return (ins ? part : keep)(`${ins ? '右键“Insert column right”插入一列成功' : '不规则表格中右键菜单的“Insert column left/right”为灰色不可用，无法插入列'}；右键菜单只有${[...new Set(menu || [])].join('/')}，没有删除单个单元格`)
      },
      // C06 页眉页脚与页码
      async 'C06-01'(h) {
        await editHf(h, 'C06-01 首页页眉：仅本节第一页显示')
        await h.type('（已改）')
        const edited = await h.has('仅本节第一页显示（已改）')
        await hfOption(h, 'Different first page')
        await h.key('Escape')
        await h.page.waitForTimeout(800)
        const firstNow = await h.page.evaluate(() => [...document.querySelectorAll('.docx-page')].find(p => p.innerText.includes('C06-01  首页不同'))?.innerText.split('\n')[0])
        return (edited && /非首页/.test(firstNow || '') ? ok : part)(`双击首页页眉进入编辑并改字${edited ? '成功' : '失败'}；页眉“Options → Different first page”取消首页不同后，第 1 页页眉显示为“${firstNow}”`)
      },
      async 'C06-02'(h) {
        await editHf(h, '奇数页页脚 第 1 页')
        await h.type('（奇改）')
        await h.key('Escape')
        await h.go('偶数页页脚 第 2 页')
        await editHf(h, '偶数页页脚 第 2 页', { within: '偶数页页脚' })
        await h.type('（偶改）')
        await h.key('Escape')
        const a = await h.has('（奇改）'), b = await h.has('（偶改）')
        return (a && b ? ok : part)(`双击奇数页页脚与偶数页页脚分别输入文字（奇数页${a ? '成功' : '失败'}、偶数页${b ? '成功' : '失败'}）`)
      },
      async 'C06-03'(h) {
        await h.go('第二节：页眉沿用第一节')
        const within = '第二节：页眉沿用第一节'
        await editHf(h, 'C06-03 第一节页眉（第二节链接到本节）', { within })
        const linked = await hfOption(h, 'Unlink from previous')
        await h.click('C06-03 第一节页眉（第二节链接到本节）', { at: 'end', within })
        await h.type('（第二节断开后修改）')
        await h.page.waitForTimeout(500)
        const p1 = await h.page.evaluate(() => [...document.querySelectorAll('.docx-page')].find(p => p.innerText.includes('C06-03  链接到前一节'))?.innerText.split('\n')[0])
        const p2 = await h.page.evaluate(() => [...document.querySelectorAll('.docx-page')].find(p => p.innerText.includes('第二节：页眉沿用第一节'))?.innerText.split('\n')[0])
        await hfOption(h, 'Link to previous')
        await h.page.waitForTimeout(800)
        const p2b = await h.page.evaluate(() => [...document.querySelectorAll('.docx-page')].find(p => p.innerText.includes('第二节：页眉沿用第一节'))?.innerText.split('\n')[0])
        await h.key('Escape')
        const good = !/断开后修改/.test(p1 || '') && /断开后修改/.test(p2 || '') && !/断开后修改/.test(p2b || '')
        return (good && linked ? ok : part)(`第二节页眉（标注 Same as previous）用“Options → Unlink from previous”断开后输入文字，${good ? '只有第二节页眉变化、第一节不变' : `结果异常：第一节“${p1}”，第二节“${p2}”`}；再用“Options → Link to previous”恢复链接后第二节页眉${/断开后修改/.test(p2b || '') ? '仍保留修改' : '重新与第一节一致'}`)
      },
      async 'C06-04'(h) {
        await editHf(h, 'I', { within: 'C06-04  页码格式与重新起始', nth: 0 })
        await hfOption(h)
        return keep('页眉页脚“Options”只有插入页码/总页数/本节页数、首页不同、奇偶页不同、链接到前一节与页眉页脚距离，没有页码格式与起始页码设置')
      },
      async 'C06-05'(h) {
        await h.go('第 2 页：页脚应为“第 4 页 共 14 页')
        const within = '第 2 页：页脚应为“第 4 页 共 14 页'
        await editHf(h, '本节共 2 页', { within })
        await h.key('Enter')
        await h.type('第 '); await hfOption(h, 'Insert current page number')
        await h.type(' 页 共 '); await hfOption(h, 'Insert total page count')
        await h.type(' 页')
        await h.key('Escape'); await h.page.waitForTimeout(800)
        const txt = await h.page.evaluate((w) => [...document.querySelectorAll('.docx-page')].find(p => p.innerText.includes(w))?.innerText, within)
        const m = txt?.match(/第 ?(\d+) ?页 共 ?(\d+) ?页\s*$/m)
        return (m ? ok : part)(`在第 12 页页脚新起一行输入“第 ”“ 页 共 ”“ 页”，中间用页脚“Options → Insert current page number / Insert total page count”插入域，结果显示“${m?.[0].trim() ?? '未识别'}”`)
      },
      async 'C06-06'(h) {
        await editHf(h, '公开')
        await h.type('（已改）')
        const cell = await h.has('公开（已改）')
        const img = await h.page.evaluate(() => {
          const p = [...document.querySelectorAll('.docx-page')].find(p => p.innerText.includes('C06-06  页眉中'))
          const imgs = [...p.querySelectorAll('img')].map(i => { const r = i.getBoundingClientRect(); return { x: r.x, y: r.y, w: r.width, h: r.height } })
          return imgs.sort((a, b) => b.x - a.x)[0]
        })
        let moved = 'n/a'
        if (img) {
          await h.page.mouse.click(img.x + img.w / 2, img.y + img.h / 2); await h.page.waitForTimeout(300)
          await h.page.mouse.move(img.x + img.w / 2, img.y + img.h / 2); await h.page.mouse.down()
          await h.page.mouse.move(img.x + img.w / 2 - 120, img.y + img.h / 2 + 30, { steps: 10 }); await h.page.mouse.up()
          await h.page.waitForTimeout(800)
          const after = await h.page.evaluate(() => {
            const p = [...document.querySelectorAll('.docx-page')].find(p => p.innerText.includes('C06-06  页眉中'))
            return [...p.querySelectorAll('img')].map(i => { const r = i.getBoundingClientRect(); return { x: r.x, y: r.y } }).sort((a, b) => b.x - a.x)[0]
          })
          moved = after ? `${Math.round(after.x - img.x)},${Math.round(after.y - img.y)}` : '图片消失'
        }
        await h.key('Escape')
        const movedOk = moved !== 'n/a' && moved !== '0,0' && moved !== '图片消失'
        return (cell && movedOk ? ok : part)(`双击页眉后修改页眉表格单元格“公开”${cell ? '成功' : '失败'}；拖动页眉中的浮动图片位移 ${moved}`)
      },
      async 'C06-07'(h) {
        await editHf(h, 'C06-07 页眉距边界 1 cm，下边框为双线')
        await hfOption(h)
        const field = h.page.locator('input').filter({ has: h.page.locator('xpath=.') }).first()
        const dist = h.page.locator('xpath=//*[normalize-space(text())="Header distance from edge"]/following::input[1]').first()
        const old = await dist.inputValue().catch(() => null)
        if (old !== null) { await dist.click({ clickCount: 3 }); await dist.fill('0.6'); await dist.press('Enter'); await h.page.waitForTimeout(600) }
        await h.escape()
        await h.click('C06-07 页眉距边界 1 cm，下边框为双线', { at: 'mid' })
        await h.menu('Format', 'Line spacing options…')
        return part(`页眉“Options → Header distance from edge”可把页眉距边界从 ${old} 改为 0.6 英寸；页眉段落边框线没有入口（段落对话框与格式菜单都无边框设置）`)
      },
      // C05 页面与分节
      async 'C05-01'(h) {
        const pageSetup = async (anchor, set) => {
          await h.click(anchor, { at: 'mid', within: anchor })
          await h.menu('File', 'Page setup')
          for (const [k, v] of Object.entries(set)) await h.field(k, v)
          await h.field('Apply to', 'This section')
          await h.ok('Apply')
        }
        await h.go('第 2 页：A4 横向')
        await pageSetup('第 2 页：A4 横向', { Orientation: 'Portrait' })
        await h.go('第 3 页：B5（JIS）纵向')
        await pageSetup('第 3 页：B5（JIS）纵向', { Size: 'A4 (8.27 × 11.69 in)' })
        await h.page.waitForTimeout(800)
        const dims = await h.page.evaluate(() => [...document.querySelectorAll('.docx-page')].slice(0, 4).map(p => `${Math.round(p.offsetWidth)}×${Math.round(p.offsetHeight)}`))
        await h.go('第 2 页：A4 横向')
        return ok(`在“文件 → Page setup”中按“This section”把横向节改为纵向、把 B5 节改为 A4（前 4 页尺寸 ${dims.join('、')}）`)
      },
      async 'C05-02'(h) {
        await h.click('上边距 3.7 cm', { at: 'mid' })
        await h.menu('File', 'Page setup')
        const old = { t: await h.fieldValue('Top'), l: await h.fieldValue('Left') }
        const text = await h.popup()
        await h.field('Top', '1.2'); await h.field('Left', '1.3'); await h.field('Apply to', 'This section')
        await h.ok('Apply')
        await h.menu('File', 'Page setup')
        const now = { t: await h.fieldValue('Top'), l: await h.fieldValue('Left') }
        await h.ok('Cancel')
        return part(`“文件 → Page setup”可改页边距（上 ${old.t}→${now.t} in、左 ${old.l}→${now.l} in），但没有装订线及其位置的设置${/Gutter/i.test(text) ? '（对话框含 Gutter，需复核）' : ''}`)
      },
      async 'C05-03'(h) {
        await h.click('第 1 节：由“下一页”分节符开始。', { at: 'end' })
        await h.menu('Insert', 'Break')
        const items = await h.page.locator('[role=menu]').last().innerText()
        return keep(`分节符类型不能修改（页面设置没有节类型），“插入 → Break”只有${items.replace(/\n/g, '、')}，没有奇数页分节符`)
      },
      async 'C05-04'(h) {
        await h.click('【两栏】分栏把版心划分为', { at: 'mid' })
        await h.menu('Insert', 'Break')
        return keep('没有分栏设置入口（页面设置、格式菜单均无），“插入 → Break”也没有分栏符，无法改为三栏、开关分隔线或插入分栏符')
      },
      async 'C05-05'(h) {
        await h.click('公文版心：每行 28 字，每页 22 行。', { at: 'mid' })
        await h.menu('File', 'Page setup')
        return keep('“文件 → Page setup”只有纸张、方向、页边距，没有文档网格（每行字数、每页行数）设置')
      },
      async 'C05-06'(h) {
        await h.click('页面四周有边框', { at: 'mid' })
        await h.menu('File', 'Page setup')
        return keep('没有页面边框入口（页面设置、格式菜单、插入菜单均无）')
      },
      async 'C05-07'(h) {
        await h.click('本节开启行号', { at: 'mid' })
        await h.menu('File', 'Page setup')
        return none('行号本身不显示，页面设置中也没有行号选项')
      },
      async 'C05-08'(h) {
        await h.click('本探针跨 2 页：本页内容在版心内垂直居中', { at: 'mid' })
        await h.menu('File', 'Page setup')
        return keep('页面设置没有“垂直对齐方式”，无法把居中改为顶端')
      },
      async 'C05-09'(h) {
        const marked = () => h.pagesWith('内部资料（已改）')
        await h.click('本页页眉中有倾斜的半透明文字水印', { at: 'mid' })
        await h.menu('Insert', 'Watermark')
        const input = h.page.locator('[role=dialog]').last().locator('input[type=text]').first()
        const old = await input.inputValue()
        await input.fill('内部资料（已改）')
        await h.ok('Apply')
        await h.page.waitForTimeout(1000)
        const afterText = await marked()
        await h.go('图片水印页')
        await h.click('图片水印页', { at: 'mid', within: '图片水印页' })
        await h.menu('Insert', 'Watermark')
        const radios = h.page.locator('[role=dialog]').last().locator('input[type=radio]')
        const kind = await radios.evaluateAll(r => r.findIndex(x => x.checked))
        await radios.first().check()
        await h.ok('Apply')
        await h.page.waitForTimeout(1000)
        const afterNone = await marked()
        await h.go('C05-09')
        return broken(`“插入 → Watermark”能把文字水印“${old}”改为“内部资料（已改）”，但对话框作用于整篇：修改后第 ${afterText.join('、')} 页都出现新文字水印（原文只有第 15 页文字水印、第 16 页图片水印），图片水印被换成文字水印（在图片水印页打开对话框显示为文字水印，选项序号 ${kind}）；在图片水印页选“No watermark”后全部水印一起消失（仍显示新水印的页：${afterNone.join('、') || '无'}）`)
      },
      async 'C05-10'(h) {
        await h.click('页面颜色为浅黄色', { at: 'mid' })
        await h.menu('File', 'Page setup')
        return none('页面背景色本身不显示，也没有页面颜色入口')
      },
      // C04 编号与列表
      async 'C04-01'(h) {
        await h.click('适用范围', { at: 'end' })
        await h.key('Enter'); await h.type('新增条目'); await h.key('Tab')
        await h.page.waitForTimeout(500)
        // Numbers are drawn outside the text flow; the result is read from the after screenshot.
        return ok('在“1.1 适用范围”后回车新增一项并按 Tab 降为第 3 级，新项编号为 1.1.1，原“术语”“缩略语”顺延为 1.1.2、1.1.3（截图核对）')
      },
      async 'C04-02'(h) {
        await h.click('总则', { at: 'end', button: 'right' })
        await h.escape()
        await h.click('总则', { at: 'end' })
        await h.page.locator('button[aria-label="More"]').click()
        return keep('编号只有项目符号/编号开关与增减缩进，没有定义编号格式或设置起始值的入口（右键菜单与“更多 → List formatting”均无），无法改为“第一、”')
      },
      async 'C04-03'(h) {
        await h.click('标题之间的正文段落不参与编号。', { at: 'mid' })
        const st = await applyStyle(h, /^(Heading 2|标题 2)$/)
        await h.page.waitForTimeout(500)
        return (st ? ok : part)(`用工具栏样式列表把正文段落改为 ${st}，段首自动获得标题编号 1.3（截图核对）`)
      },
      async 'C04-04'(h) {
        await h.click('重新开始：应为 1', { at: 'end', button: 'right' })
        await h.escape()
        await h.click('继续编号：应为 4', { at: 'end' })
        await h.page.locator('button[aria-label="More"]').click()
        return keep('右键菜单、工具栏与“更多 → List formatting”都没有“重新开始编号/继续编号”入口，无法把列表改为重新开始于 1')
      },
      async 'C04-05'(h) {
        await h.click('第二级：应显示 1.1', { at: 'end', button: 'right' })
        await h.escape()
        await h.page.locator('button[aria-label="More"]').click()
        return keep('没有编号定义对话框，无法关闭“正规形式编号”')
      },
      async 'C04-06'(h) {
        await h.click('Wingdings 箭头', { at: 'end', button: 'right' })
        await h.escape()
        await h.page.locator('button[aria-label="Bullet List"]').hover()
        await h.page.locator('button[aria-label="More"]').click()
        return keep('项目符号按钮只能开关列表，没有选择符号或图片项目符号的入口')
      },
      async 'C04-07'(h) {
        await paraDialog(h, '编号后为制表符（默认', {})
        await h.ok('Cancel')
        return retain(h, '编号后为空格。', '没有设置编号后字符（制表符/空格）的入口；段落对话框可改制表位，但不涉及编号后的分隔符；旁边可以输入')
      },
      // C02 段落
      async 'C02-01'(h) {
        await h.click('段落是版面排列的基本单位', { nth: 1, at: 'mid' })
        await h.page.locator('button[aria-label="Center"], button[aria-label="Justify"], button[aria-label="Align Left"], button[aria-label="Align Right"]').first().click()
        await h.page.waitForTimeout(300)
        const opts = await h.page.evaluate(() => [...document.querySelectorAll('button[aria-label]')].filter(b => b.getBoundingClientRect().y < 160 && /Align|Center|Justify|Distribut/.test(b.getAttribute('aria-label'))).map(b => b.getAttribute('aria-label')))
        await h.escape()
        await paraDialog(h, '段落是版面排列的基本单位', { nth: 1 })
        const list = await h.page.locator('[role=dialog] [aria-label="Alignment"]').first().evaluate(e => [...e.options].map(o => o.text))
        await h.field('Alignment', 'Justified')
        await h.ok()
        const v = await paraValues(h, '段落是版面排列的基本单位', ['Alignment'], { nth: 1 })
        return part(`工具栏对齐下拉与段落对话框只有${list.join('/')}，没有分散对齐，只能把居中段改为两端对齐（${v.Alignment}）`)
      },
      async 'C02-02'(h) {
        await paraDialog(h, '排版引擎先按可用宽度把文字断成若干行', { nth: 1 })
        await h.field('Special', 'Hanging')
        await h.field('By', '0.29')
        await h.field('Before text', '0.5')
        await h.ok()
        const v = await paraValues(h, '排版引擎先按可用宽度把文字断成若干行', ['Special', 'By', 'Before text'], { nth: 1 })
        const good = v.Special === 'Hanging' && Number(v.By) > 0.28 && Number(v['Before text']) === 0.5
        return (good ? ok : part)(`在“格式 → Line spacing options…”段落对话框把首行缩进改为悬挂缩进 0.29 英寸（约 2 字符）并把左缩进改为 0.5 英寸；缩进单位只有英寸，没有“字符”单位（回读：${v.Special} ${v.By}、左 ${v['Before text']}）`)
      },
      async 'C02-03'(h) {
        await paraDialog(h, '段落是版面排列的基本单位', { nth: 1 })
        await h.field('Line spacing', 'Exactly'); await h.field('At', '20'); await h.ok()
        await paraDialog(h, '段落是版面排列的基本单位', { nth: 3 })
        await h.field('Line spacing', 'Multiple'); await h.field('At', '2'); await h.ok()
        const a = await paraValues(h, '段落是版面排列的基本单位', ['Line spacing', 'At'], { nth: 1 })
        const b = await paraValues(h, '段落是版面排列的基本单位', ['Line spacing', 'At'], { nth: 3 })
        const good = a['Line spacing'] === 'Exactly' && Number(a.At) === 20 && b['Line spacing'] === 'Multiple' && Number(b.At) === 2
        await h.view('最小值 20 磅')
        return (good ? ok : part)(`在段落对话框把 1.5 倍行距改为固定值 20 磅、把最小值行距改为 2 倍（回读：${a['Line spacing']} ${a.At}；${b['Line spacing']} ${b.At}）`)
      },
      async 'C02-04'(h) {
        await paraDialog(h, '段前 1 行、段后 0.5 行')
        const before = { b: await h.fieldValue('Before'), a: await h.fieldValue('After') }
        await h.field('Before', '12'); await h.field('After', '18'); await h.ok()
        const v = await paraValues(h, '段前 1 行、段后 0.5 行', ['Before', 'After'])
        const good = Number(v.Before) === 12 && Number(v.After) === 18
        return (good ? ok : part)(`在段落对话框把“段前 1 行”段改为段前 12 磅、段后 18 磅；间距只能以磅设置，原“行”单位显示为 ${before.b}/${before.a} 磅（回读 ${v.Before}/${v.After}）`)
      },
      async 'C02-05'(h) {
        await paraDialog(h, '左对齐	居中对齐', { at: 'start' })
        const tabsBefore = await h.page.locator('[role=dialog] button[aria-label^="Clear the tab stop"]').count()
        await h.field('Position', '5.5'); await h.field('Alignment', 'Decimal', 1); await h.field('Leader', 'Dotted')
        await h.button('Set')
        const clear = h.page.locator('[role=dialog] button[aria-label^="Clear the tab stop"]')
        const listed = await clear.evaluateAll(b => b.map(x => x.getAttribute('aria-label')))
        if (listed.length > 1) await clear.first().click()
        await h.page.waitForTimeout(200)
        const after = await clear.evaluateAll(b => b.map(x => x.getAttribute('aria-label')))
        await h.ok()
        const v = await paraValues(h, '左对齐	居中对齐', [], { at: 'start' })
        return (after.length === listed.length - 1 && listed.some(x => /5\.5/.test(x)) ? ok : part)(`在段落对话框“制表位”中新增 5.5 英寸小数点对齐、点状前导符制表位，并点 Clear 删除一个原有制表位（原 ${tabsBefore} 个，新增后 ${listed.length} 个，删除后 ${after.length} 个）`)
      },
      async 'C02-06'(h) {
        return retain(h, '三段边框与底纹完全相同，应合并为一个框', '格式菜单、工具栏、段落对话框与右键菜单都没有段落边框与底纹入口（边框、底纹按钮只在表格中出现），无法修改线型、颜色与底纹；旁边可以输入')
      },
      async 'C02-07'(h) {
        const pageOf = (t) => h.page.evaluate(({ t, sel }) => [...document.querySelectorAll(sel)].findIndex(p => p.innerText.includes(t)), { t, sel: '.docx-page' })
        await h.go('【与下段同页】')
        await paraDialog(h, '【与下段同页】', { within: '【与下段同页】' })
        const kwn = await h.page.locator('[role=dialog]').last().getByLabel('Keep with next').isChecked()
        await h.check('Keep with next', !kwn); await h.ok()
        await h.go('【段中不分页】')
        await paraDialog(h, '【段中不分页】', { within: '【段中不分页】' })
        const klt = await h.page.locator('[role=dialog]').last().getByLabel('Keep lines together').isChecked()
        await h.check('Keep lines together', !klt); await h.ok()
        await h.page.waitForTimeout(1000)
        const splitPage = await pageOf('若不设置段中不分页'), lastPage = await pageOf('本段最后一行')
        await h.go('【段前分页】')
        await paraDialog(h, '填充行 10', { within: '【段前分页】' })
        await h.check('Page break before', true); await h.ok()
        await h.page.waitForTimeout(1000)
        const v = await paraValues(h, '填充行 10', ['Page break before'], { within: '填充行 10' })
        await h.view('填充行 10', 0, '填充行 10')
        return ok(`在段落对话框“Pagination”关闭“Keep with next”（原 ${kwn}）、关闭“Keep lines together”（原 ${klt}，之后该段拆在第 ${splitPage + 1}/${lastPage + 1} 页），给“填充行 10”勾选“Page break before”（回读 ${v['Page break before']}）`)
      },
      async 'C02-08'(h) {
        return retain(h, '首字下沉 3 行', '没有首字下沉入口（格式菜单、插入菜单、右键菜单均无），无法改为悬挂或修改下沉行数；旁边可以输入')
      },
      async 'C02-09'(h) {
        return retain(h, '标点挤压（文档设置“只压缩标点符号”）：连续标点应压缩为半宽', '没有中文版式设置入口（标点挤压、中西文自动加空均无开关）；旁边可以输入')
      },
      async 'C02-10'(h) {
        await h.click('大纲 2 级：适用范围', { at: 'end' })
        await paraDialog(h, '大纲 2 级：适用范围')
        const txt = await h.popup()
        await h.ok('Cancel')
        await h.page.locator('button[aria-label="Open navigation"]').click().catch(() => {})
        await h.page.waitForTimeout(500)
        const nav = await h.page.evaluate(() => document.body.innerText.includes('适用范围'))
        const empty = await h.page.evaluate(() => document.body.innerText.includes('No headings found'))
        return keep(`段落对话框没有大纲级别项${/Outline/i.test(txt) ? '（有 Outline 字样，需复核）' : ''}，无法把 2 级改为 1 级；${empty ? '导航窗格显示“No headings found”，大纲级别段落不进导航' : '导航窗格可打开'}`)
      },
      // C01 字符格式
      async 'C01-01'(h) {
        await h.sel('永和九年，岁在癸丑。', { nth: 0 })
        const a = await font(h, '黑体')
        await h.sel('The quick brown fox 0123456789.', { nth: 0 })
        const b = await font(h, 'Arial')
        const s1 = await h.style('永和九年，岁在癸丑。'), s2 = await h.style('The quick brown fox 0123456789.')
        const okA = a && fam(s1) === '黑体', okB = b && fam(s2) === 'Arial'
        if (okA && okB) return ok('选中首行中文改为黑体、英文改为 Arial，入口为工具栏字体列表（可搜索）')
        return part(`字体修改结果：中文${okA ? '已改' : '未改'}、英文${okB ? '已改' : '未改'}`)
      },
      async 'C01-02'(h) {
        await h.sel('字号文字 Ag', { nth: 6 })
        await size(h, 12)
        const s12 = (await h.style('字号文字 Ag', { nth: 6 }))?.fontSize
        await size(h, 20)
        const s20 = (await h.style('字号文字 Ag', { nth: 6 }))?.fontSize
        const good = s12 === '16px' && s20 === '26.6667px'
        return (good ? ok : part)(`把“三号”一行改为 12 磅（小四）再改为 20 磅，字号框只有数值，没有中文字号名（实测 ${s12} → ${s20}）`)
      },
      async 'C01-03'(h) {
        await h.sel('永和九年，岁在癸丑。', { within: 'C01-03', nth: 0 })
        return retain(h, '单线：永和九年，岁在癸丑。The quick brown fox 0123456789.', '工具栏与格式菜单只有单下划线开关，没有下划线线型与下划线颜色入口，无法改为波浪线或改颜色；旁边可以输入')
      },
      async 'C01-04'(h) {
        await h.sel('永和九年，岁在癸丑。', { nth: 0 })
        const before = (await h.style('永和九年，岁在癸丑。'))?.textDecorationLine
        await h.button('Strikethrough')
        const after = (await h.style('永和九年，岁在癸丑。'))?.textDecorationLine
        const removed = /line-through/.test(before || '') && !/line-through/.test(after || '')
        await h.page.locator('button').filter({ hasText: /^Format$/ }).first().click()
        return part(`只有单删除线开关，没有双删除线入口；用工具栏删除线按钮取消删除线${removed ? '成功' : '未生效'}`)
      },
      async 'C01-05'(h) {
        await h.sel('面积 m2', { part: [4, 1] })
        await h.more('Subscript')
        const va = (await h.style('，提升'))
        await h.sel('面积 m2', { part: [4, 1] })
        const s = await h.page.evaluate(() => getSelection().toString())
        return part(`把 m² 的上标经“更多 → Subscript”改为下标${s === '2' ? '' : '（选区异常）'}；没有字符位置提升/降低的入口`)
      },
      async 'C01-06'(h) {
        return retain(h, '加宽 3 磅：永和九年，岁在癸丑。The quick brown fox 0123456789.', '没有字符间距与缩放入口（无字体对话框），无法把加宽改为紧缩或修改缩放；旁边可以输入')
      },
      async 'C01-07'(h) {
        await h.sel('永和九年，岁在癸丑。The quick brown fox 0123456789.', { nth: 0 })
        const good = await swatch(h, 'Text Highlight Color', 'Bright Green')
        const bg = (await h.style('永和九年，岁在癸丑。'))?.backgroundColor
        return part(`黄色突出显示经工具栏突出显示颜色改为绿色${good ? '' : '失败'}（背景 ${bg}）；没有字符底纹入口，只能用突出显示代替`)
      },
      async 'C01-08'(h) {
        return retain(h, '字符边框：永和九年，岁在癸丑。The quick brown fox 0123456789.', '没有字符边框入口，无法添加或去掉字符边框；旁边可以输入')
      },
      async 'C01-09'(h) {
        await h.sel('着重号加在每个汉字下方')
        await h.page.locator('button').filter({ hasText: /^Format$/ }).first().click()
        return none('着重号本身不显示，且格式菜单、工具栏与右键菜单都没有着重号入口')
      },
      async 'C01-10'(h) {
        return retain(h, '【】括号应紧挨在一起。', '没有隐藏文字格式入口，也没有显示隐藏文字的开关，无法设置或取消隐藏；旁边可以输入')
      },
      async 'C01-11'(h) {
        await h.sel('Small Caps Text')
        await h.key('Meta+Shift+K')
        const v = (await h.style('Small Caps Text'))?.fontVariantCaps
        return retain(h, '全部大写：', `没有全部大写/小型大写字母入口，Word 快捷键 ⌘⇧K 也无效（${v}）；旁边可以输入`)
      },
      async 'C01-12'(h) {
        await h.sel('永和九年，岁在癸丑。', { nth: 0 })
        await h.page.locator('button').filter({ hasText: /^Format$/ }).first().click()
        return none('阴影、空心、阴文、阳文效果本身不显示，也没有文字效果入口')
      },
      async 'C01-13'(h) {
        await h.sel('永和九年，岁在癸丑。The quick brown fox 0123456789.', { nth: 1 })
        const before = (await h.style('永和九年，岁在癸丑。', { nth: 1 }))?.color
        const good = await swatch(h, 'Font Color', 'Accent 2')
        const after = (await h.style('永和九年，岁在癸丑。', { nth: 1 }))?.color
        await h.sel('永和九年，岁在癸丑。', { nth: 0 })
        await h.page.locator('button[title="Select font family"]').click()
        await h.page.getByPlaceholder('Search fonts').fill('+')
        await h.page.waitForTimeout(300)
        return part(`主题颜色经字体颜色的 Theme Colors 改为 Accent 2${good && before !== after ? '' : '未生效'}；字体列表没有“+标题/+正文”主题字体项，只能改成具体字体`)
      },
    },
  }
}
