function escape(value) {
  return String(value)
    .replaceAll("&", "&amp;")
    .replaceAll("<", "&lt;")
    .replaceAll(">", "&gt;")
    .replaceAll('"', "&quot;")
}

function html(strings, ...values) {
  return strings.reduce((out, part, i) => out + escape(values[i - 1]) + part)
}
