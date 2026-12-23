function maxArea(height) {

    let left = 0
    let right = height.length - 1
    let maxArea = 0

    while(left < right){
        let least = Math.min(height[left], height[right])
        maxArea = Math.max(maxArea, least * (right - left))

        if(least === height[left]){
            left++
        }else{
            right--
        }
    }

    return maxArea
}
