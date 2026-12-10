<script setup lang="ts">
// ONE_COLUMN_TEXT: title + body, Community Meetups badge top-right. Optional ::callout:: (orange box).
import Chrome from '../components/Chrome.vue'
const props = defineProps<{ titleWidth?: number, bodyTop?: number, bodyWidth?: number }>()
</script>

<template>
  <div class="slidev-layout dbt dbt-default">
    <Chrome badge />
    <div class="box" :style="{ left: '58px', top: '53px', width: `${props.titleWidth ?? 565}px`, height: '122px' }"><slot /></div>
    <div class="box" :style="{ left: '58px', top: `${props.bodyTop ?? 180}px`, width: `${props.bodyWidth ?? 612}px` }"><slot name="body" /></div>
    <div v-if="$slots.callout" class="callout" style="left:60px;top:362px;width:609px;height:108px"><div><slot name="callout" /></div></div>
  </div>
</template>
