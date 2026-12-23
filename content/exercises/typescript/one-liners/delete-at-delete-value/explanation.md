`deleteAt`: splice(i, 1)
`deleteValue`: items.splice(items.indexOf(value), 1). Guard the -1 in real code: splice(-1, 1) deletes the last element
