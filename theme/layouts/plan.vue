<script setup lang="ts">
// TITLE_ONLY variants with orange squares (variant 1-4). Optional qr: shows a QR/image on the right.
import { computed } from 'vue'
import Chrome from '../components/Chrome.vue'
const props = withDefaults(defineProps<{ variant?: 1 | 2 | 3 | 4, qr?: string, qrRounded?: boolean, titleTop?: number, titleWidth?: number, bodyTop?: number, bodyWidth?: number }>(), { variant: 1 })
const v = computed(() => Number(props.variant))
</script>

<template>
  <div class="slidev-layout dbt dbt-plan">
    <Chrome :bg="`bg-squares-${v}`" :overlays="['grid-overlay', `squares-${v}`]" :number-color="v === 2 ? 'dark' : 'light'" />
    <div class="box" :style="{ left: '58px', top: `${props.titleTop ?? 53}px`, width: `${props.titleWidth ?? 385}px`, height: '122px' }"><slot /></div>
    <div class="box" :style="{ left: '58px', top: `${props.bodyTop ?? 187}px`, width: `${props.bodyWidth ?? (v === 1 && !qr ? 487 : 404)}px` }"><slot name="body" /></div>
    <img v-if="qr" class="qr" :class="{ rounded: qrRounded }" :src="qr" alt="">
  </div>
</template>
