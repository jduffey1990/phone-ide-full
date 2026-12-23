function isValid(s) {
    let pairs = {
        "{": "}",
        "[": "]",
        "(": ")"
    };
    let stacky = [];

    for(let char of s){
        if(pairs[char]){
            stacky.push(char);
        } 
        else {
            let top = stacky.pop();
            if(pairs[top] !== char){
                return false;
            }
        }
    }
    
    return stacky.length === 0;
}
