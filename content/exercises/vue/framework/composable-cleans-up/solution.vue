<script>
import { onMounted, onUnmounted, ref } from "vue"

export function useWindowWidth() {
  const width = ref(window.innerWidth)
  const update = () => {
    width.value = window.innerWidth
  }
  onMounted(() => window.addEventListener("resize", update))
  onUnmounted(() => window.removeEventListener("resize", update))
  return width
}
</script>

<script setup>
const width = useWindowWidth()
</script>

<template>
  <p v-if="width < 600">Compact layout</p>
  <p v-else>Wide layout, {{ width }}px</p>
</template>
