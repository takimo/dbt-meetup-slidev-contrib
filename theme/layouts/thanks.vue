<script setup lang="ts">
// Closing page. Title bottom-left, ::subtitle:: (orange mono) under it.
import Chrome from '../components/Chrome.vue'
</script>

<template>
  <div class="slidev-layout dbt dbt-thanks">
    <Chrome badge :mark="false" />
    <div class="box" style="left:29px;top:389px;width:891px;height:81px"><slot /></div>
    <div class="box mono-accent" style="left:29px;top:489px;width:397px;height:22px;padding-top:0"><slot name="subtitle" /></div>
  </div>
</template>

<style scoped>
.dbt-thanks :deep(h1) { font-size: 56px; } /* 42pt */
</style>
