<script>
export const ThemeKey = Symbol("theme")
</script>

<script setup>
import { provide, ref } from "vue"

const theme = ref("dark")

function toggleTheme() {
  theme.value = theme.value === "dark" ? "light" : "dark"
}

provide(ThemeKey, { theme: theme.value, toggleTheme })
</script>

<template>
  <div :class="theme">
    <slot />
  </div>
</template>
