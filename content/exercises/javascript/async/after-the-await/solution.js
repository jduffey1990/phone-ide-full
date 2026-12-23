async function step(log) {
  log("step start")
  await null
  log("step after await")
}

function snippet(log) {
  log("A")
  step(log)
  Promise.resolve().then(() => log("then"))
  log("B")
}

const predicted = ["A", "step start", "B", "step after await", "then"]
