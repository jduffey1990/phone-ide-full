<script setup>
import { computed, ref } from "vue"

const products = ref([
  { id: 1, name: "Headlamp" },
  { id: 2, name: "Wool socks" },
])
const query = ref("")
const newName = ref("")

const visible = computed(() => {
  const q = query.value.toLowerCase()
  return products.value.filter((p) => p.name.toLowerCase().includes(q))
})

function add() {
  products.value.push({ id: Date.now(), name: newName.value })
  newName.value = ""
}
</script>

<template>
  <input v-model="query" placeholder="Filter" />
  <ul>
    <li v-for="p in visible" :key="p.id">{{ p.name }}</li>
  </ul>
  <input v-model="newName" placeholder="New product" />
  <button @click="add">Add</button>
</template>
