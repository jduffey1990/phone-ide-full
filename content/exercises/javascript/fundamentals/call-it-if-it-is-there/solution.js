function save(doc, hooks) {
  hooks?.onSave?.(doc)
  return doc.id
}
