<script setup lang="ts">
// <DbtIcon id="r01-c05" :size="38" /> : an icon from the template's Iconography slide (row/column).
import { icon } from '../utils/assets'
withDefaults(defineProps<{ id: string, size?: number }>(), { size: 38 })
</script>

<template>
  <img class="dbt-icon" :src="icon(id)" :style="{ width: `${size}px`, height: `${size}px` }" alt="">
</template>
