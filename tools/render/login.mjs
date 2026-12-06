// Open a visible browser window with a persistent profile so the tester can sign in to a hosted product once.
// node tools/render/login.mjs <quirekit-repo> <profile-name> <url>
// The profile lives in .profiles/<profile-name> (ignored by git); close the window when signed in.
// Some products sign in with session cookies that a closed browser drops, so while the window is open the
// sign-in state is also saved every few seconds to .profiles/<profile-name>.state.json for the renderers.
import { createRequire } from 'node:module'
import { join, resolve } from 'node:path'

const [repoArg, profile, url] = process.argv.slice(2)
const { chromium } = createRequire(join(resolve(repoArg), 'package.json'))('@playwright/test')
const dir = resolve(import.meta.dirname, '../../.profiles', profile)
const context = await chromium.launchPersistentContext(dir, { headless: false, viewport: null, locale: 'zh-CN' })
const page = context.pages()[0] ?? await context.newPage()
await page.goto(url)
const stateFile = resolve(import.meta.dirname, '../../.profiles', profile + '.state.json')
const timer = setInterval(() => context.storageState({ path: stateFile }).catch(() => {}), 3000)
context.on('close', () => clearInterval(timer))
await new Promise(done => context.on('close', done))
