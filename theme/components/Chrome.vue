<script setup lang="ts">
// Shared background + footer used by every layout. Coordinates are in px on a 960x540 canvas
// (1pt in the original Google Slides template = 4/3 px).
import { computed } from 'vue'
import { useSlideContext } from '@slidev/client'
import { asset } from '../utils/assets'

const props = withDefaults(defineProps<{
  bg?: string            // background image (theme/assets/<bg>.png) or 'none'
  overlays?: string[]    // full-bleed transparent overlays drawn on top of bg
  badge?: boolean        // Community Meetups badge at the top-right
  mark?: boolean         // small dbt mark at the bottom-left
  number?: boolean       // slide number at the bottom-right
  numberColor?: 'light' | 'dark'
}>(), { bg: 'bg-grid', overlays: () => ['grid-overlay'], badge: false, mark: true, number: true, numberColor: 'light' })

const { $page } = useSlideContext()
const bgUrl = computed(() => props.bg === 'none' ? undefined : asset(props.bg))
</script>

<template>
  <div class="dbt-chrome">
    <img v-if="bgUrl" class="dbt-full" :src="bgUrl" alt="">
    <img v-for="o in overlays" :key="o" class="dbt-full" :src="asset(o)" alt="">
    <img v-if="badge" class="dbt-badge" :src="asset('badge')" alt="">
    <img v-if="mark" class="dbt-mark" :src="asset('dbt-mark')" alt="">
    <div v-if="number" class="dbt-number" :class="numberColor">{{ $page }}</div>
  </div>
</template>
