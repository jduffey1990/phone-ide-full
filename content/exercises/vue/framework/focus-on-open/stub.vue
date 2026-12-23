<script setup>
import { ref } from "vue"

const query = ref("")
</script>

<template>
  <div class="dialog">
    <input ref="search" v-model="query" placeholder="Search" />
  </div>
</template>
