<script setup lang="ts">
// Iconography reference page: every icon of the template. labels: true shows the ids for <DbtIcon id="...">.
import Chrome from '../components/Chrome.vue'
import IconGrid from '../components/IconGrid.vue'
defineProps<{ labels?: boolean }>()
</script>

<template>
  <div class="slidev-layout dbt dbt-icons">
    <Chrome bg="none" :overlays="[]" :mark="false" :number="false" />
    <div class="box" style="left:20px;top:12px;width:600px;height:60px"><slot /></div>
    <div class="grid"><IconGrid :labels="labels" /></div>
  </div>
</template>

<style scoped>
.dbt-icons :deep(h1) { font-size: 32px; }
.grid { position: absolute; left: 24px; top: 84px; width: 912px; }
</style>
