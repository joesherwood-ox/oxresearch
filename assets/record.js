// Only published editorial records enter this script. Reader submissions never do.
(async function showCorrections() {
  'use strict'
  const slug = document.querySelector('[data-ox-corrections]')?.dataset.oxCorrections
  const panel = document.getElementById('oxr-updates')
  const entries = document.getElementById('oxr-entries')
  if (!slug || !/^[a-z0-9]+(-[a-z0-9]+)*$/.test(slug) || !panel || !entries) return

  const plain = (s, min, max) => typeof s === 'string' && s.length >= min && s.length <= max &&
    s.trim() === s && !/[<>\u0000-\u001f\u007f-\u009f\u200b-\u200f\u202a-\u202e\u2066-\u2069]/.test(s)

  // Domain diversity is a cross-check. The fact-checker verifies source quality,
  // independence, and whether each source directly supports the correction.
  function publisher(source) {
    if (!plain(source?.title, 5, 220) || !plain(source.url, 10, 2048) || !source.url.startsWith('https://') || /[\\\s]/.test(source.url)) return null
    try {
      const u = new URL(source.url)
      if (u.protocol !== 'https:' || u.username || u.password || u.port ||
          !/^(?:[a-z0-9]+(?:-+[a-z0-9]+)*\.)+[a-z]{2,}$/.test(u.hostname) ||
          /\.(?:local|localhost|internal|test|invalid|example|onion)$/.test(u.hostname)) return null
      const labels = u.hostname.split('.')
      const n = /^(?:ac|co|com|edu|gov|gob|go|net|org)$/.test(labels.at(-2)) && labels.at(-1).length === 2 ? 3 : 2
      return labels.length >= n ? labels.slice(-n).join('.') : null
    } catch { return null }
  }

  function valid(row) {
    if (!Number.isSafeInteger(row?.issue) || row.issue < 1 ||
        !plain(row.date, 10, 10) || !/^\d{4}-\d{2}-\d{2}$/.test(row.date) ||
        !plain(row.before, 12, 600) || !plain(row.after, 1, 600) || row.before === row.after ||
        !plain(row.reason, 20, 700) || !Array.isArray(row.sources) ||
        row.sources.length < 2 || row.sources.length > 6) return false
    const date = new Date(row.date)
    if (isNaN(date) || date.toISOString().slice(0, 10) !== row.date) return false
    const domains = row.sources.map(publisher)
    return !domains.includes(null) && new Set(domains).size >= 2
  }

  const prose = 'p, li, figcaption, .finding span, .sources, .prose, #note'
  const exclude = [
    'script, style, noscript, template, code, pre, svg, math, nav, footer, dialog',
    'a, button, form, input, label, select, textarea, output, [role="button"], [role="link"]',
    'q, blockquote, .pull, .by, [hidden], [aria-live], [contenteditable]',
    '[data-ox-corrections], [class^="oxr-"], [class*=" oxr-"], [id^="oxr-"]',
    '#atlas, #siteBody, #yearReport, #cs-sub, #proof, .audit, .controls, .legend, .tip'
  ].join(', ')

  // Count matches even across inline elements, then require a single safe text node.
  // This preserves citations, highlights, event handlers and interactive chart data.
  function correct(roots, row) {
    let root
    for (const el of roots) {
      const s = el.textContent
      const start = s.indexOf(row.before)
      if (start === -1) continue
      if (root || s.indexOf(row.before, start + 1) !== -1) return false
      root = el
    }
    if (!root) return false
    const walker = document.createTreeWalker(root, NodeFilter.SHOW_TEXT)
    while (walker.nextNode()) {
      const node = walker.currentNode
      const start = node.data.indexOf(row.before)
      if (start === -1) continue
      const parent = node.parentElement
      const passage = parent.closest(prose)
      if (parent.closest(exclude) || /[“”"«»‘]|(?:^|\s)'\S/.test(passage.textContent)) return false
      node.replaceData(start, row.before.length, row.after)
      return true
    }
    return false
  }

  function append(parent, tag, text) {
    const el = document.createElement(tag)
    el.textContent = text
    parent.append(el)
    return el
  }

  function note(row, changed) {
    const entry = document.createElement(entries.matches('ol, ul') ? 'li' : 'article')
    entry.className = 'oxr-entry'
    const when = new Date(row.date).toLocaleDateString('en-US', {dateStyle:'long', timeZone:'UTC'})
    append(entry, 'time', when).dateTime = row.date
    append(entry, 'strong', changed ? 'Corrected in the article' : 'Correction note only · original text unchanged')
    for (const [label, wording] of [['Earlier wording', row.before], ['Corrected wording', row.after]]) {
      const p = append(entry, 'p', '')
      append(p, 'b', label + ' ')
      p.append('“' + wording + '”')
    }
    append(entry, 'p', row.reason)
    const refs = append(entry, 'p', '')
    row.sources.forEach((source, i) => {
      if (i) refs.append(' · ')
      const link = append(refs, 'a', source.title)
      link.href = source.url
      link.target = '_blank'
      link.rel = 'noopener noreferrer'
    })
    entries.prepend(entry)
    panel.hidden = false
  }

  try {
    const response = await fetch('/research/' + slug + '/corrections.json',
      {credentials:'omit', cache:'no-cache', redirect:'error'})
    if (!response.ok) throw Error()
    const rows = await response.json()
    if (!Array.isArray(rows)) throw Error()
    if (!rows.length) return
    const roots = [...document.querySelectorAll(prose)].filter(el =>
      !el.closest(exclude) && !el.parentElement.closest(prose))
    const seen = new Set()
    for (const row of rows) {
      if (!valid(row) || seen.has(row.issue)) continue
      seen.add(row.issue)
      note(row, correct(roots, row))
    }
  } catch {
    append(entries, entries.matches('ol, ul') ? 'li' : 'p', 'Correction history is temporarily unavailable.')
    panel.hidden = false
  }
})()
