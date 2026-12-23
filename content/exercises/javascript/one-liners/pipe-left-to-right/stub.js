function pipe(...fns) {
  return (x) => fns.reduceRight((value, f) => f(value), x)
}
