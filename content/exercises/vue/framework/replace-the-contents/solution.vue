<script setup>
import { onMounted, ref } from "vue"

const todos = ref([])

onMounted(async () => {
  const res = await fetch("https://jsonplaceholder.typicode.com/todos?_limit=5")
  todos.value = await res.json()
})
</script>

<template>
  <ul>
    <li v-for="t in todos" :key="t.id">{{ t.title }}</li>
  </ul>
</template>
