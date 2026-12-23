let computed = 0
function computeArea(shape) {
  computed++
  return shape.width * shape.height
}

const areas = new WeakMap()

function area(shape) {
  if (!areas.has(shape)) areas.set(shape, computeArea(shape))
  return areas.get(shape)
}
