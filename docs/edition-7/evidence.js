(() => {
  const field = document.getElementById('audit-field')
  const picker = document.getElementById('audit-case')
  const panel = document.getElementById('audit-result')
  const names = {genre: 'Document type', subscriber: 'Subscribing organization', training: 'AI model training'}
  function add(tag, parent, value) {
    const element = document.createElement(tag)
    element.textContent = value
    parent.append(element)
    return element
  }
  function render(records) {
    const selected = records[Number(picker.value)]
    panel.replaceChildren()
    if (!selected) return
    const answers = add('dl', panel, '')
    answers.className = 'answer-grid'
    for (const [label, value] of [['OpenAI', selected.openai], ['Google', selected.google], ['Final decision', selected.final_label]]) {
      const cell = add('div', answers, '')
      add('dt', cell, label)
      add('dd', cell, value)
    }
    add('p', panel, selected.source_note)
    const pages = selected.evidence_pages.split(',').map(page => page.trim())
    const link = add('a', panel, 'Open source PDF · ' + (pages.length === 1 ? 'p. ' : 'pp. ') + pages.join(', ') + ' ↗')
    link.href = selected.url.split('#')[0] + '#page=' + pages[0]
  }
  fetch('edition-7/decisions.json').then(response => {
    if (!response.ok) throw new Error('Unavailable')
    return response.json()
  }).then(records => {
    function filter() {
      picker.replaceChildren()
      records.forEach((row, index) => {
        if (!field.value || field.value === row.field) picker.add(new Option(row.case + ' · ' + names[row.field], index))
      })
      render(records)
    }
    field.addEventListener('change', filter)
    picker.addEventListener('change', () => render(records))
    filter()
  }).catch(() => { panel.textContent = 'The interactive decisions are unavailable. The CSV below contains the source notes.' })
})()
