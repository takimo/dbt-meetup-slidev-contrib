<script setup lang="ts">
// TITLE_AND_BODY_1: title, ::subtitle::, two text columns ::left:: ::right::
import Chrome from '../components/Chrome.vue'
</script>

<template>
  <div class="slidev-layout dbt">
    <Chrome badge />
    <div class="box" style="left:47px;top:47px;width:864px;height:58px"><slot /></div>
    <div class="box" style="left:47px;top:105px;width:490px;height:34px;font-size:10.67px"><slot name="subtitle" /></div>
    <div class="box" style="left:47px;top:219px;width:316px;height:227px"><slot name="left" /></div>
    <div class="box" style="left:439px;top:219px;width:316px;height:227px"><slot name="right" /></div>
  </div>
</template>
