<script setup lang="ts">
// Renders every icon with its id, to pick icons for <DbtIcon>.
import { icon, iconIds } from '../utils/assets'
defineProps<{ labels?: boolean }>()
</script>

<template>
  <div class="dbt-icon-grid" :class="{ labels }">
    <figure v-for="id in iconIds" :key="id">
      <img :src="icon(id)" :alt="id">
      <figcaption v-if="labels">{{ id }}</figcaption>
    </figure>
  </div>
</template>
