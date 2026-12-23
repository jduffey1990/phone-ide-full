function prices(text) {
  return (text.match(/(?<=\$)\d+(?:\.\d+)?/g) ?? []).map(Number)
}
