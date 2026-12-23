<script setup>
const rating = defineModel({ type: Number, default: 0 })
</script>

<template>
  <div role="radiogroup">
    <button
      v-for="n in 5"
      :key="n"
      role="radio"
      :aria-checked="n === rating"
      @click="rating = n"
    >
      {{ n <= rating ? "*" : "." }}
    </button>
  </div>
</template>
