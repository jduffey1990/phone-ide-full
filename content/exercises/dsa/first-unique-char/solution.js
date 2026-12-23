function firstUniqChar(s) {
    let mapper = new Map()

    for(let i= 0; i< s.length;i++){
        if(mapper.get(s[i])){
            mapper.set(s[i], mapper.get(s[i]) + 1)
        }else{
            mapper.set(s[i], 1)
        }
    }

    for(let [key, value] of mapper){
        if(value === 1){
            return s.indexOf(key)
        }
        else continue
    }
    return -1
}
