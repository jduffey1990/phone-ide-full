`withTimeout`: Promise.race([task, new Promise((resolve) => setTimeout(() => resolve('timeout'), ms))])
