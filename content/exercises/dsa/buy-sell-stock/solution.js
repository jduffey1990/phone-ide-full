function maxProfit(prices) {
    if(prices.length <= 1){
        return 0
    }

    const final = [Infinity, 0]

    for(let price of prices){
        final[0] = Math.min(final[0], price)

        const profit = price - final[0]

        final[1] = Math.max(final[1], profit)
    }

    return final[1]
    
}
