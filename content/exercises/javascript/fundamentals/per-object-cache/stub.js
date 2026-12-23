let computed = 0
function computeArea(shape) {
  computed++
  return shape.width * shape.height
}

function area(shape) {
  return computeArea(shape)
}
