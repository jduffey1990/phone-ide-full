`withoutVowels`: text.replace(/[aeiou]/gi, '')
`camelToSnake`: name.replace(/[A-Z]/g, (letter) => '_' + letter.toLowerCase()): the replacement can be a function
`lettersAndDigits`: text.toLowerCase().replace(/[^a-z0-9]/g, '')
