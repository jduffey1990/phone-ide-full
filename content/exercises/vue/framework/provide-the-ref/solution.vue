<script>
export const ThemeKey = Symbol("theme")
</script>

<script setup>
import { provide, readonly, ref } from "vue"

const theme = ref("dark")

function toggleTheme() {
  theme.value = theme.value === "dark" ? "light" : "dark"
}

provide(ThemeKey, { theme: readonly(theme), toggleTheme })
</script>

<template>
  <div :class="theme">
    <slot />
  </div>
</template>
