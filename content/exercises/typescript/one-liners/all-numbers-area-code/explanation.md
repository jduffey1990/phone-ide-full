`allNumbers`: text.match(/\d+/g) ?? []: match returns null, not [], when nothing matches
`areaCode`: phone.match(/\((\d{3})\)/)?.[1]: index 1 is the first capture group
