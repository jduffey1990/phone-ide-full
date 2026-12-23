<script>
import { onMounted, onUnmounted, ref } from "vue"
</script>

<script setup>
const width = useWindowWidth()
</script>

<template>
  <p v-if="width < 600">Compact layout</p>
  <p v-else>Wide layout, {{ width }}px</p>
</template>
