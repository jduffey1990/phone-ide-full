<script setup>
import { ref, watch } from "vue"

const products = ref([
  { id: 1, name: "Headlamp" },
  { id: 2, name: "Wool socks" },
])
const query = ref("")
const newName = ref("")

const visible = ref([])
watch(query, (q) => {
  visible.value = products.value.filter((p) => p.name.toLowerCase().includes(q.toLowerCase()))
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
