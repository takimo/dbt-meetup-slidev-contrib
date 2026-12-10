<script setup lang="ts">
// TITLE_AND_BODY_1_1: text on the left, full-height photo on the right. frontmatter image.
import Chrome from '../components/Chrome.vue'
import Photo from '../components/Photo.vue'
defineProps<{ image?: string }>()
</script>

<template>
  <div class="slidev-layout dbt">
    <Chrome bg="bg-plain" :overlays="[]" />
    <div class="box" style="left:55px;top:64px;width:392px;height:107px"><slot /></div>
    <div class="box" style="left:55px;top:178px;width:392px;height:34px;font-size:12px"><slot name="subtitle" /></div>
    <div class="box" style="left:55px;top:241px;width:392px;height:204px"><slot name="body" /></div>
    <Photo :src="image" :x="549" :y="0" :w="410" :h="540" />
  </div>
</template>

<style scoped>
:deep(h1) { font-size: 34.67px; } /* 26pt: fits 2 lines */
</style>
