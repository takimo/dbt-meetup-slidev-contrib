<script setup lang="ts">
// TITLE_1: presentation title page.
import Chrome from '../components/Chrome.vue'
</script>

<template>
  <div class="slidev-layout dbt dbt-cover">
    <Chrome bg="bg-title" badge :number="false" />
    <div class="box" style="left:60px;top:38px;width:625px;height:149px"><slot /></div>
    <div class="box subtitle" style="left:60px;top:211px;width:625px;height:117px"><slot name="subtitle" /></div>
  </div>
</template>

<style scoped>
.dbt-cover :deep(h1) { font-size: 64px; line-height: 1.15; } /* 48pt */
</style>
