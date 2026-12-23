<script setup>
import { onMounted, reactive } from "vue"

let todos = reactive([])

onMounted(async () => {
  const res = await fetch("https://jsonplaceholder.typicode.com/todos?_limit=5")
  todos = reactive(await res.json())
})
</script>

<template>
  <ul>
    <li v-for="t in todos" :key="t.id">{{ t.title }}</li>
  </ul>
</template>
