// Tabs on the probe matrix, the compare picker, and a click-to-zoom lightbox for screenshots.
document.querySelectorAll('.tabs').forEach((bar) => {
  bar.addEventListener('click', (event) => {
    const button = event.target.closest('button[data-tab]')
    if (!button) return
    bar.querySelectorAll('button').forEach((b) => b.setAttribute('aria-selected', String(b === button)))
    document.querySelectorAll('[data-panel]').forEach((panel) => { panel.hidden = panel.dataset.panel !== button.dataset.tab })
  })
})

document.querySelectorAll('form.picker').forEach((form) => {
  form.addEventListener('submit', (event) => {
    event.preventDefault()
    const order = form.dataset.order.split(',')
    const pair = [form.a.value, form.b.value].sort((x, y) => order.indexOf(x) - order.indexOf(y))
    if (pair[0] !== pair[1]) location.href = `${form.dataset.base}${pair[0]}-vs-${pair[1]}/`
  })
})

document.addEventListener('click', (event) => {
  const link = event.target.closest('a.zoom')
  if (!link || event.metaKey || event.ctrlKey) return
  event.preventDefault()
  const box = document.createElement('div')
  box.className = 'lightbox'
  box.innerHTML = `<img src="${link.href}" alt="">`
  box.addEventListener('click', () => box.remove())
  document.addEventListener('keydown', function close(e) { if (e.key === 'Escape') { box.remove(); document.removeEventListener('keydown', close) } })
  document.body.append(box)
})
