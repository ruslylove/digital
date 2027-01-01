---
# You can also start simply with 'default'
theme: seriph
# random image from a curated Unsplash collection by Anthony
# like them? see https://unsplash.com/collections/94734566/slidev
background: https://cover.sli.dev
# some information about your slides (markdown enabled)
title: Welcome to 010113025 Digital Circuit & Logic Design
transition: fade
# enable MDC Syntax: https://sli.dev/features/mdc
mdc: true
# open graph
# seoMeta:
#  ogImage: https://cover.sli.dev
# lineNumbers: true
favicon: '/img/60348.jpg'
author: Ruslee Sutthaweekul, PhD
semester: auto   # auto = from today's date (Jul-Oct: 1/year, Nov-Dec: 2/year, Jan-Jun: 2/year-1); or fix e.g. 2/2025
subject: 010113025 Digital Circuit & Logic Design
hideInToc: true
# Digital Circuit and Logic Design
---
# {{ $slidev.configs.subject }}

Presented by {{ $slidev.configs.author }}

Semester <Semester />

<div @click="$slidev.nav.next" class="mt-12 py-1" hover:bg="white op-10">
  Press Space for next page <carbon:arrow-right />
</div>

<div class="abs-br m-6 text-xl">
  <button @click="$slidev.nav.openInEditor()" title="Open in Editor" class="slidev-icon-btn">
    <carbon:edit />
  </button>
  <a href="https://github.com/ruslylove/digital" target="_blank" class="slidev-icon-btn">
    <carbon:logo-github />
  </a>
</div>
---
hideInToc: true
---

# Contents
<Toc maxDepth='1' columns='1'/>
---
src: lecture_0.md
---
---
src: lecture_1.md
---
---
src: lecture_2.md
---
---
src: lecture_3.md
---
---
src: lecture_4.md
---
---
src: lecture_5.md
---
---
src: lecture_6.md
---
---
src: lecture_7.md
---
---
src: lecture_8.md
---
---
src: lecture_9.md
---
---
src: lecture_10.md
---
---
src: lecture_end.md
---
---
src: mini_project_26.md
---