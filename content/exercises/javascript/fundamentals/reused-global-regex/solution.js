const CODE = /^[A-Z]{3}\d{3}$/

function validCodes(list) {
  return list.filter((s) => CODE.test(s))
}
