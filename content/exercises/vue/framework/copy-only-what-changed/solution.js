function cart(state, action) {
  switch (action.type) {
    case "setQty": {
      const items = state.items.map((i) => (i.id === action.id ? { ...i, qty: action.qty } : i))
      return { ...state, items }
    }
    default:
      return state
  }
}
