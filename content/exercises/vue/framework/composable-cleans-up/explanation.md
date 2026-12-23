`onMounted` and `onUnmounted` do not take a component.
While Vue runs a component's `setup`, it sets a module-level pointer to that component instance, and every hook registered during that time is pushed onto the instance it points to.
A composable called from `setup` runs inside that window, so its hooks land on the calling component, and each component that calls it gets its own `width`, its own `update`, and its own cleanup.

`removeEventListener` needs the very same function that was added, which is why `update` is a named constant rather than two inline arrows.

The pointer is only set during synchronous `setup`.
Call a composable after an `await` or inside a click handler and the hooks have no instance to attach to; Vue warns and the cleanup never runs.

Rule of thumb: call composables at the top level of `setup`, and let each one undo whatever it started.
