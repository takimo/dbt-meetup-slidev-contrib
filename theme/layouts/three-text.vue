<script setup lang="ts">
// TITLE_AND_BODY: title, ::subtitle::, three text columns ::col1:: ::col2:: ::col3::
import Chrome from '../components/Chrome.vue'
</script>

<template>
  <div class="slidev-layout dbt">
    <Chrome badge />
    <div class="box" style="left:47px;top:47px;width:864px;height:58px"><slot /></div>
    <div class="box" style="left:47px;top:105px;width:490px;height:34px;font-size:10.67px"><slot name="subtitle" /></div>
    <div class="box" style="left:47px;top:219px;width:217px;height:227px"><slot name="col1" /></div>
    <div class="box" style="left:312px;top:219px;width:217px;height:227px"><slot name="col2" /></div>
    <div class="box" style="left:577px;top:219px;width:217px;height:227px"><slot name="col3" /></div>
  </div>
</template>
