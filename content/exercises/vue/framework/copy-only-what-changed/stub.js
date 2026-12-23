function cart(state, action) {
  switch (action.type) {
    case "setQty": {
      const item = state.items.find((i) => i.id === action.id)
      item.qty = action.qty
      return state
    }
    default:
      return state
  }
}
