<script setup lang="ts">
// Rounded photo placeholder. Absolute position in px on the 960x540 canvas.
withDefaults(defineProps<{ src?: string, x: number, y: number, w: number, h: number, rounded?: boolean }>(), { rounded: true })
</script>

<template>
  <div class="dbt-photo" :class="{ rounded, empty: !src }"
       :style="{ left: `${x}px`, top: `${y}px`, width: `${w}px`, height: `${h}px` }">
    <img v-if="src" :src="src" alt="">
  </div>
</template>
