<script setup lang="ts">
// SECTION_HEADER: centered section title.
import Chrome from '../components/Chrome.vue'
</script>

<template>
  <div class="slidev-layout dbt dbt-section">
    <Chrome bg="bg-section" :overlays="[]" :mark="false" :number="false" />
    <div class="box center" style="left:67px;top:226px;width:827px;height:88px"><slot /></div>
  </div>
</template>

<style scoped>
.dbt-section :deep(h1) { font-size: 48px; } /* 36pt */
</style>
