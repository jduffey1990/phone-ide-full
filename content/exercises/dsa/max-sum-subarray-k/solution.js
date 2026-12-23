function maxSumSubarray(nums, k) {
    if(k >= nums.length){
        return nums.reduce((acc,b) => acc+b, 0)
    }
    let left = 0
    let right = k - 1
    let total = nums.slice(left, k).reduce((acc, b) => acc+b, 0)
    let curr = total
    while(right < nums.length - 1){
        curr = curr - nums[left]
        left++
        right++
        curr = curr + nums[right]
        total = Math.max(curr, total)
    }
    return total
}
