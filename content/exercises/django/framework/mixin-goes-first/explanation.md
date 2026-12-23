`as_view()` returns a function that builds the view instance and calls `self.dispatch(request)`.
Python looks `dispatch` up along the method resolution order, which follows the bases left to right: `ProfileView`, `View`, `LoginRequiredMixin`, `AccessMixin`, `object`.
`View.dispatch` is found first, and it calls `get` directly, never `super().dispatch()`, so the mixin's check is never reached.

With the mixin first, `LoginRequiredMixin.dispatch` runs, checks `request.user.is_authenticated`, and either returns `handle_no_permission()` (a redirect to `LOGIN_URL?next=...`) or calls `super().dispatch()`, which is `View.dispatch`.

Rule of thumb: mixins on the left, the base view class last.
