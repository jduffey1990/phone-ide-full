`setup` runs before Vue renders anything, so at that point there is no `<input>` to focus.

During the first render, Vue creates the element, and the `ref="search"` attribute makes it write that element into the matching template ref.
`onMounted` callbacks are queued until the component's whole subtree has been inserted into the document, so by then `searchInput.value` is the real `<input>`.
When the parent's `v-if` turns false, the component unmounts and the ref goes back to `null`; the next open mounts a fresh component and the hook runs again.

`useTemplateRef("search")` is Vue 3.5.
Before that, the same thing is `const search = ref(null)`, where the variable name must match the `ref` attribute.

If the input itself were behind a `v-if` inside this component, it would not exist at mount time; watch the template ref instead, or `await nextTick()` after flipping the condition.

Rule of thumb: touch the DOM in `onMounted` or after `nextTick`, never directly in `setup`.
