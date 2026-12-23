<script setup>
import { ref, watch } from "vue"

const props = defineProps({ userId: { type: Number, required: true } })

const user = ref(null)
const loading = ref(false)
const error = ref(null)

watch(
  () => props.userId,
  async (id, _oldId, onCleanup) => {
    const controller = new AbortController()
    onCleanup(() => controller.abort())

    loading.value = true
    error.value = null
    try {
      const res = await fetch(`https://jsonplaceholder.typicode.com/users/${id}`, {
        signal: controller.signal,
      })
      if (!res.ok) throw new Error(`HTTP ${res.status}`)
      user.value = await res.json()
    } catch (e) {
      if (controller.signal.aborted) return
      error.value = e
    } finally {
      if (!controller.signal.aborted) loading.value = false
    }
  },
  { immediate: true },
)
</script>

<template>
  <p v-if="loading">Loading...</p>
  <p v-else-if="error">Could not load: {{ error.message }}</p>
  <p v-else-if="user">{{ user.name }}, {{ user.email }}</p>
</template>
