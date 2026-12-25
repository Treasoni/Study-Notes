# 差异定位

- 原文直接要求准备 JPEG，未说它是封面，也未说明可跳过。
- 新增用途、相对路径说明和无图写法；保留示例和相同目录，局部改正验收口径。
- 2026-12-25 本机固定快照：`src/content.config.ts` 中 `image` 可省略且默认空串；`PostPage.astro` 将其传给文章卡片，`src/pages/posts/[...slug].astro` 显示文章封面。
