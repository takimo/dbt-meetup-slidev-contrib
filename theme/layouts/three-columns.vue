<script setup lang="ts">
// TITLE_AND_TWO_COLUMNS (3 columns with icons). frontmatter icons: [img path or icon id x3]; slots ::col1:: ::col2:: ::col3::
import Chrome from '../components/Chrome.vue'
import { icon } from '../utils/assets'
const props = withDefaults(defineProps<{ icons?: string[] }>(), { icons: () => [] })
const src = (s: string) => s.includes('/') ? s : icon(s)
const xs = [64, 340, 615]
</script>

<template>
  <div class="slidev-layout dbt dbt-cols">
    <Chrome badge />
    <div class="box" style="left:64px;top:47px;width:611px;height:145px"><slot /></div>
    <template v-for="(x, i) in xs" :key="i">
      <img v-if="props.icons[i]" class="col-icon" :src="src(props.icons[i])" :style="{ left: `${x + 9}px` }" alt="">
      <div class="box col" :style="{ left: `${x}px`, top: '289px', width: '208px', height: '161px' }"><slot :name="`col${i + 1}`" /></div>
    </template>
  </div>
</template>

<style scoped>
.dbt-cols :deep(h1) { font-size: 32px; line-height: 1.3; } /* 24pt */
.col-icon { position: absolute; top: 232px; width: 37px; height: 38px; z-index: 1; }
.col :deep(h4) { font-size: 16px; margin: 0 0 16px; }
.col :deep(p) { font-size: 12.5px; line-height: 1.3; margin: 0 0 13px; }
</style>
