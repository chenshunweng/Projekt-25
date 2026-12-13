# 网站 UI 优化 SOP

版本 1.0 · 2026-12-13 · Loki

适用于摄影站、SparKüche 和 3D 询价站。每轮选一个真实用户任务，先记录基线，再验证改动。摄影站以从作品选购到结账为例。

## 1　明确范围与备份

- 记录目标页面、目标用户、语言、成功条件和禁止改动项。摄影站保留原色、原构图、无水印浏览、版权与授权入口。禁止公开原图和客户信息。
- 修改前读项目 AGENTS.md，核对远端默认分支、最近提交、协作分支和未合并 PR。保存基线提交号和待改文件副本，使用独立分支。上线前再次比较，发现并行变更就合并并重测。
- 将测试流量与客户数据分开。默认屏蔽分析请求，不提交真实表单、不扣款。

## 2　选择评审方法

| 工具 | 要回答的问题 | 产出 |
|---|---|---|
| Taste Skill | 用户进来第一眼看到作品还是界面装饰？ | 删减分散注意力的元素，明确页面主次 |
| Frontend Design | 字体、图像和间距能否保持品牌一致？ | 选定一种布局，给出关键页面示例 |
| Apple Design | 点击是否即时反馈，弹窗是否可退出，动画能否中断？ | 交互状态、返回和减少动态效果方案 |
| UI UX Pro Max | 有哪些适合当前任务的布局与交互参考？ | 搜索建议并按实际场景筛选，不机械套用 |
| Web Design Guidelines | 语义、焦点、键盘、触控和图片加载是否可靠？ | 文件、选择器、复现步骤和验收条件 |
| Playwright 与 Chromium | 问题能否复现，改动后是否消失？ | 基线、复测和未覆盖项 |

安装检查需确认 SKILL.md 名称、依赖、引用文件和兼容性。会话未发现新技能时，直接读取本地规则并执行可用脚本，不将文件安装等同于自动调用。此次仅在云端安装。Taste 移除了不兼容的 Claude Stop 自动钩子。Apple Design 选用 VastFuture 社区版。

## 3　按客户路径检查

1. 首页进入图库，打开一横一竖两张作品，验证放大、返回、收藏和推荐作品切换。确认语言与主题不丢失。
2. 从具体作品进入单张下载、三张包和实体印刷入口。逐项核对作品编号、价格、主推例外、选图方式和交付说明。普通单张必须带作品标识。三张包不得误导买家包含主推。
3. 切换德、英、中三语，检查长标题、货币和结账语言。用 Tab、Enter、Escape 走完弹窗，核对关闭后焦点、滚动和可见性。
4. 至少覆盖 375、390、1440 像素。检查横向溢出、文字截断、浅深主题、减少动态效果、图片失败状态。项目主要触控入口目标高度至少 44 CSS 像素。检查目标间距和实际可点区域。
5. 用慢速网络与刷新检查首屏闪烁和布局移动。表单测试需覆盖空值、错误、重复提交和恢复。未实测的部分逐项注明。

## 4　修复与交付

- 先修错款、错图、无法购买、隐私暴露，再修遮挡、误触和语言，最后调视觉细节。每条问题记录页面、条件、预期、实际、根因和改动。
- 优先改共享组件。在相同视口和语言下重跑基线，检查相邻功能。阻断交易或隐私风险未解决时停止发布。
- 获授权后提交 PR 和 CHANGELOG，写清原因、方法、依赖、测试与回滚点。合并后对正式域名抽查版本、资产缓存和核心路径。异常时只回滚本次修改。
- 简报分开记录本地测试、线上验证、真实询价和实收。

## 5　首轮执行记录

对象为 [主推作品](https://www.chenshunweng.com/photo/berlin-berlin-20-the-long-avenue.html) 和 [销售页](https://www.chenshunweng.com/prints.html)。采用网页及脚本本地副本，外部图片、第三方请求和统计被阻断。三语各测 375 浅色减动效、390 深色、1440 浅色，共 18 组。未检查原图视觉质量、真实设备、支付和邮件交付。

| 检查 | 基线 | 本地试修后 |
|---|---|---|
| 页面横向溢出 | 0/18 | 0/18 |
| 最小付款链接高度 | 约 21 px | 44 px |
| 销售页未传 locale 的付款链接 | 每页 2 个 | 0 个 |
| 普通单张链接缺作品编号 | 0 个 | 0 个 |
| 主推作品实体弹窗可打开并用 Escape 关闭 | 9/9 | 9/9 |

试修在页面渲染后应用。给 a.bundle-link 设置 inline-flex、居中及最小高度 44px。对 buy.stripe.com 的链接，仅在没有 locale 时补当前页面语言，保留其余参数。正式接入应在组件生成与语言切换时调用。仅验证参数存在，未验证 Stripe 最终显示语言。未发布，未改收款配置。

## 6　安装来源与版本

- [taste-skill](https://github.com/leonxlnx/taste-skill/tree/952435f63acece7d2fcb4b4d3c1786c1c43603e0/skills/taste-skill)
- [frontend-design](https://github.com/anthropics/skills/tree/c82f95bc9d46711013adb11f692bcd915f559ce0/skills/frontend-design)
- [web-design-guidelines](https://github.com/vercel-labs/agent-skills/tree/18e8440f8e9eebe072fe1617bf19af957e942a97/skills/web-design-guidelines)
- [ui-ux-pro-max](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/tree/dc798091282c826f85948d65968ac75492e62b9d/.claude/skills/ui-ux-pro-max)
- [apple-design](https://github.com/VastFuture/apple-design-skills/tree/85e8e2363b713506e1d5b6e07a0eb2da66be1bc3/skills/apple-design)
