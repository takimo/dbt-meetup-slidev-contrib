<script setup lang="ts">
// SECTION_TITLE_AND_DESCRIPTION: big title + ::subtitle:: on the left, ::body:: on an orange panel on the right.
import Chrome from '../components/Chrome.vue'
</script>

<template>
  <div class="slidev-layout dbt dbt-facts">
    <Chrome bg="bg-plain" :overlays="[]" number-color="dark" />
    <div class="panel" />
    <div class="box" style="left:61px;top:76px;width:356px;height:209px"><slot /></div>
    <div class="box subtitle" style="left:61px;top:278px;width:356px;height:130px"><slot name="subtitle" /></div>
    <div class="box body" style="left:588px;top:76px;width:334px;height:388px"><slot name="body" /></div>
  </div>
</template>

<style scoped>
.panel { position: absolute; left: 548px; top: 0; width: 412px; height: 540px; background: var(--dbt-orange); }
.dbt-facts :deep(h1) { font-size: 56px; line-height: 1.15; } /* 42pt */
.subtitle { font-size: 28px; line-height: 1.3; }              /* 21pt */
.body { font-size: 21.33px; line-height: 1.3; } /* 16pt */
</style>
