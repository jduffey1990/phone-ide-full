Write `useWindowWidth()`: it returns a ref holding the window's current width, kept up to date as the window resizes.

Any component can call it.
Mounting and unmounting ten components that use it must leave no listeners behind.

Write it in the plain `<script>` block, under the import; the `<script setup>` block already calls it.
In a real app it lives in its own file, `composables/useWindowWidth.js`.
