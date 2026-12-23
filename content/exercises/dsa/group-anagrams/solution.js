function groupAnagrams(strs) {
    let final = []
    let mapper = new Map()

    for(let str of strs){
        let sorted = str.split("").sort().join("")
        if(mapper.has(sorted)){
            final[mapper.get(sorted)].push(str)
        }else{
            const index = final.length
            mapper.set(sorted, index)
            final.push([str])
        }
    }

    return final
    
}
