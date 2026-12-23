<script setup>
import { onMounted, ref, useTemplateRef } from "vue"

const query = ref("")

const searchInput = useTemplateRef("search")

onMounted(() => {
  searchInput.value.focus()
})
</script>

<template>
  <div class="dialog">
    <input ref="search" v-model="query" placeholder="Search" />
  </div>
</template>
