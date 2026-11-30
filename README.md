# 深时档案 / Deep Time Archive

![深时档案预览](preview.png)

> 把地球 46 亿年压缩成一天。一个关于地层、标本与人类位置的暗色视觉档案。

- 作者 / 设计 / 开发：康健慧
- 年份：2026
- 类型：单页视觉档案网站 / 静态站
- 入口：`深时档案.html`（单文件版）或 `index.html`（开发版，依赖 `assets/`）

## 概念

《深时档案》不是地质学教材，也不是科学标本目录。它从地球 4.54 Ga 的年龄出发，抽取六个地层断面、六张时代封面、八件馆藏和一幅全幅切片，配一条 24 小时刻度，把“深时”从抽象数字变成可以观看、拖动和停留的东西。

核心句：**如果把地球 46 亿年压缩成一天，人类只在最后 6 秒出现。**

## 页面结构

0. **开场 / INTRO**：`DEEP TIME` 字标、4.54 Ga 进度与可跳过的开屏动画。
1. **首屏 / 封面流**：`DEEP TIME` 巨型字标 + 六张时代封面 + 缩略图 scrub + 帧计数；CSS 3D 实现，不是 WebGL。
2. **地层 / Strata**：六个地层断面 + 侧边岩芯读数；滚动时当前层高亮。
3. **尺度 / Scale**：1 米 = 100 万年的 4.54 公里尺子，把人类历史压缩成 30 厘米。
4. **全幅切片 / Archive Slice**：月光峡谷的整幅地层图像，随滚动做独立视差。
5. **馆藏 / Specimens**：八件馆藏标本，按元古宙、古生代、新生代筛选；点击进入大图。
6. **一天 / One Day**：把 4.54 Ga 映射成 24 小时的可拖动表盘；事件点与事件列表双向联动。
7. **说明 / Colophon**：创作说明、数据来源、AI 图像声明、技术说明。
8. **终章 / Coda**：滚动时间带与 `NOW`，把“深时”落回当下的选择。

## 技术

- 纯 HTML / CSS / 原生 JavaScript，无框架、无构建步骤
- 开屏进度动画与页尾时间带；均可被 `prefers-reduced-motion` 关闭
- 馆藏采用 7/5 非对称马赛克；封面、馆藏与全幅峡谷图片分别参与滚动视差，方向交替
- 固定背景双层冷光与地层线，滚动视差系数/位移上限独立；不驱动内容区
- 原生光标始终可见；自定义外环在指针移动后出现，避免自定义光标失效时找不到鼠标
- WebGL1 全屏极光背景：一个全屏三角形 + 片元着色器；单 rAF + 帧间增量时间（不随打开时长加速），低分辨率、帧预算、页面隐藏暂停、`prefers-reduced-motion` 静态帧
- CSS 3D 封面流：`perspective / rotateY / translateZ`，480ms 缓动
- 原生 SVG 深时表盘 + 原生 `input[type=range]`
- 自托管 `Outfit` / `Manrope` variable fonts；中文回退系统字体
- 所有图片本地加载；单文件版把图片与字体全部 base64 内联，运行时零外部请求

## 数据来源

- International Commission on Stratigraphy, *International Chronostratigraphic Chart*
- NASA, Earth Facts
- USGS, geologic time / stratigraphy references

年代数值为公开年表的近似值，用于视觉叙事；不作为科研数据引用。

## 图像声明

页面中的六张时代封面、全幅峡谷与八件馆藏由 DashScope / Qwen-Image 生成，是对深时场景的艺术化重演，不是科学摄影，也不代表真实标本的精确外观。对应地质过程为真实公开知识。

## 部署

GitHub Pages 的建库字段、上传文件、命令与上线验收步骤见 [DEPLOY.md](DEPLOY.md)。

## 运行

- 单文件：直接双击 `深时档案.html`
- 开发版：直接双击 `index.html`（需保留 `assets/`）
- 推荐：Edge / Chrome 最新版；支持 WebGL 时显示极光背景，不支持时自动退化为静态深色渐变
- 减少动态：系统开启“减少动态效果”后，页面只显示静态极光帧，关闭自定义光标与位移动画

## 目录

```text
index.html               开发版（相对引用 assets/）
深时档案.html             单文件成品
assets/images/            15 张 AI 视觉标本（6 封面 + 1 全幅 + 8 馆藏）
assets/fonts/             Outfit / Manrope 自托管字体
截图/                     本地验收截图（.gitignore 忽略，不提交）
构建单文件.py              将图片与字体内联成单文件
README.md
```
