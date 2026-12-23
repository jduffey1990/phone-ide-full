<script setup>
import { useCartStore } from "@/stores/cart"

const cart = useCartStore()

const { count, total, addItem } = cart
</script>

<template>
  <p>{{ count }} items, {{ total }} cents</p>
  <button @click="addItem({ id: 1, price: 450 })">Add trail mix</button>
</template>
