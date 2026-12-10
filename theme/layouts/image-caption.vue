<script setup lang="ts">
// CAPTION_ONLY: title + text on the left, square photo on the right. frontmatter image.
import Chrome from '../components/Chrome.vue'
import Photo from '../components/Photo.vue'
defineProps<{ image?: string }>()
</script>

<template>
  <div class="slidev-layout dbt">
    <Chrome bg="bg-plain" :overlays="[]" />
    <div class="box" style="left:49px;top:130px;width:419px;height:125px"><slot /></div>
    <div class="box" style="left:49px;top:270px;width:423px;height:160px"><slot name="body" /></div>
    <Photo :src="image" :x="514" :y="74" :w="392" :h="392" />
  </div>
</template>
