<script setup>
import { ref } from "vue"

const rows = ref([
  { id: 1, name: "Socks" },
  { id: 2, name: "Map" },
  { id: 3, name: "Headlamp" },
])

function remove(i) {
  rows.value.splice(i, 1)
}
</script>

<template>
  <ul>
    <li v-for="(row, i) in rows" :key="row.id">
      {{ row.name }}
      <input placeholder="note" />
      <button @click="remove(i)">Remove</button>
    </li>
  </ul>
</template>
