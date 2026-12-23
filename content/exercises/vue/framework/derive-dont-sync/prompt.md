The filtered list starts empty, and a product added with the form does not appear until the filter text changes.

Fix `visible`: the `const visible = ref([])` declaration and the `watch` on `query` that fills it.
