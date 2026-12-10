<script setup lang="ts">
// SECTION_HEADER_1: centered quote + attribution (orange mono). Attribution goes in ::author::
import Chrome from '../components/Chrome.vue'
</script>

<template>
  <div class="slidev-layout dbt dbt-quote">
    <Chrome bg="bg-section" :overlays="[]" :mark="false" :number="false" />
    <div class="box center" style="left:67px;top:226px;width:827px;height:88px"><slot /></div>
    <div class="box mono-accent" style="left:315px;top:329px;width:330px;height:31px;text-align:center"><slot name="author" /></div>
  </div>
</template>

<style scoped>
.dbt-quote :deep(h1) { font-size: 40px; line-height: 1.3; } /* 30pt */
</style>
