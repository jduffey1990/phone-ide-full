<script setup>
import { computed } from "vue"

const props = defineProps({
  items: { type: Array, required: true },
  sortBy: { type: String, required: true },
})

const sorted = computed(() =>
  [...props.items].sort((a, b) => String(a[props.sortBy]).localeCompare(String(b[props.sortBy]))),
)
</script>

<template>
  <ul>
    <li v-for="(item, index) in sorted" :key="item.id">
      <slot :item="item" :index="index">{{ item[sortBy] }}</slot>
    </li>
  </ul>
</template>
