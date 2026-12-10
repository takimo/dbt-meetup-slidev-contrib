<script setup lang="ts">
// TITLE_ONLY_1_1: title + body on the left, square photo on the right. frontmatter image.
import Chrome from '../components/Chrome.vue'
import Photo from '../components/Photo.vue'
defineProps<{ image?: string }>()
</script>

<template>
  <div class="slidev-layout dbt">
    <Chrome bg="bg-plain" :overlays="[]" />
    <div class="box" style="left:58px;top:74px;width:416px;height:122px"><slot /></div>
    <div class="box" style="left:58px;top:197px;width:416px;height:190px"><slot name="body" /></div>
    <Photo :src="image" :x="520" :y="74" :w="392" :h="392" />
  </div>
</template>
