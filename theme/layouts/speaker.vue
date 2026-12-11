<script setup lang="ts">
// Single speaker. frontmatter: name, role, photo. Default slot = optional extra text.
import Chrome from '../components/Chrome.vue'
import Photo from '../components/Photo.vue'
defineProps<{ name?: string, role?: string, photo?: string }>()
</script>

<template>
  <div class="slidev-layout dbt dbt-speaker">
    <Chrome badge />
    <Photo :src="photo" :x="46" :y="142" :w="239" :h="239" :rounded="false" />
    <div class="box title name" style="left:339px;top:127px;width:367px;height:107px">{{ name }}</div>
    <div class="box role" style="left:339px;top:245px;width:394px;height:34px">{{ role }}</div>
    <div class="box" style="left:339px;top:305px;width:464px;height:98px"><slot /></div>
  </div>
</template>

<style scoped>
.name { font-size: 53.33px; display: flex; align-items: flex-end; } /* 40pt */
.role { font-size: 12px; }
</style>
