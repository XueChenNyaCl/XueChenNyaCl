---
title: 拆分 Vue 组件时我在想什么
date: 2026-12-20
category: 开发笔记
summary: 围绕职责、状态和复用，整理组件设计中的取舍。
---

## 先找变化的边界

当一个页面同时负责展示、导航和数据转换时，修改很容易牵动其他部分。我会先辨认哪些行为经常一起变化，再决定组件的边界。

## 让状态有归属

共享状态可以放在共同的父级，局部状态则留在组件内部。清楚的属性和事件能让组件之间的关系更容易追踪。

## 复用需要理由

相似的外观不一定意味着相同的职责。等到几个真实场景出现共同规律，再提取公共部分，通常更容易得到合适的接口。

## 一个简单的接口

用属性传入数据，用事件通知父组件操作。

```vue
<script setup lang="ts">
defineProps<{ title: string }>()
const emit = defineEmits<{ open: [] }>()
</script>

<template>
  <button @click="emit('open')">{{ title }}</button>
</template>
```
