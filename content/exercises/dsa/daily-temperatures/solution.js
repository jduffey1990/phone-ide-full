function dailyTemperatures(temperatures) {
    let result = new Array(temperatures.length).fill(0)
    let stacky = []
    stacky.push(0)

    for(let i = 1; i < temperatures.length; i++){
        if(stacky.length > 0){
            while(temperatures[i] > temperatures[stacky[stacky.length -1]] && stacky.length){
                let popped = stacky.pop()
                result[popped] = i - popped
            }
        }
        stacky.push(i)
    }

    return result
}
