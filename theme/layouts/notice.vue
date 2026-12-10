<script setup lang="ts">
// Organizer notice page (first page of the template). Big centered message + small note under it.
import Chrome from '../components/Chrome.vue'
import { asset } from '../utils/assets'
</script>

<template>
  <div class="slidev-layout dbt dbt-notice">
    <Chrome bg="bg-section" :overlays="[]" :mark="false" :number="false" />
    <img class="badge-small" :src="asset('badge-small')" alt="">
    <div class="box center" style="left:67px;top:182px;width:827px;height:244px"><slot /></div>
    <div class="box note" style="left:245px;top:399px;width:470px;height:90px"><slot name="note" /></div>
  </div>
</template>

<style scoped>
.badge-small { position: absolute; left: 427px; top: 48px; width: 106px; height: 106px; }
.dbt-notice :deep(h1) { font-size: 50.67px; line-height: 1.2; } /* 38pt */
.note { text-align: center; font-weight: 500; font-size: 13.33px; line-height: 1.3; }
.note :deep(p) { margin: 0; }
</style>
