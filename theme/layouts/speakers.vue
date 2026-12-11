<script setup lang="ts">
// 2 or 3 speakers. frontmatter speakers: [{ name, role, photo }, ...]
import { computed } from 'vue'
import Chrome from '../components/Chrome.vue'
import Photo from '../components/Photo.vue'
type Speaker = { name: string, role?: string, photo?: string }
const props = withDefaults(defineProps<{ speakers?: Speaker[] }>(), { speakers: () => [] })
const grid = computed(() => props.speakers.length >= 3
  ? { photo: 163, py: 86, ny: 274, ry: 347, xs: [[68, 60], [290, 279], [513, 502]], nw: 201, nh: 73, size: 24 }
  : { photo: 197, py: 92, ny: 314, ry: 405, xs: [[70, 63], [425, 418]], nw: 320, nh: 107, size: 32 })
</script>

<template>
  <div class="slidev-layout dbt dbt-speakers">
    <Chrome badge />
    <template v-for="(s, i) in speakers.slice(0, grid.xs.length)" :key="i">
      <Photo :src="s.photo" :x="grid.xs[i][0]" :y="grid.py" :w="grid.photo" :h="grid.photo" :rounded="false" />
      <div class="box title" :style="{ left: `${grid.xs[i][1]}px`, top: `${grid.ny}px`, width: `${grid.nw}px`, height: `${grid.nh}px`, fontSize: `${grid.size}px` }">{{ s.name }}</div>
      <div class="box role" :style="{ left: `${grid.xs[i][1]}px`, top: `${grid.ry}px`, width: `${grid.nw}px` }">{{ s.role }}</div>
    </template>
  </div>
</template>

<style scoped>
.role { font-size: 10.67px; }
</style>
