<script setup lang="ts">
// MAIN_POINT: square photo on the left, title + body on the right. frontmatter image.
import Chrome from '../components/Chrome.vue'
import Photo from '../components/Photo.vue'
defineProps<{ image?: string }>()
</script>

<template>
  <div class="slidev-layout dbt">
    <Chrome bg="bg-plain" :overlays="[]" />
    <Photo :src="image" :x="62" :y="74" :w="392" :h="392" />
    <div class="box" style="left:500px;top:74px;width:416px;height:122px"><slot /></div>
    <div class="box" style="left:500px;top:197px;width:416px;height:190px"><slot name="body" /></div>
  </div>
</template>
