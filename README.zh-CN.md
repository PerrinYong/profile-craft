# ProfileCraft — 证据驱动的 GitHub 个人主页与开发者作品集设计工具包

[English](README.md) | 简体中文

<p>
  <kbd>Agent Skill</kbd>&nbsp;
  <kbd>Claude Code · OpenCode · Codex</kbd>&nbsp;
  <kbd>Playwright 四态真实渲染</kbd>&nbsp;
  <kbd>版式与断链自动审计</kbd>&nbsp;
  <kbd>MIT License</kbd>
</p>

围绕 **真实身份（Identity）、价值承诺（Promise）、作品证据（Proof）与下一步行动（Action）** 设计 GitHub Profile README 与开发者个人主页——用桌面/移动 × 深色/浅色四态真实浏览器渲染验证视觉效果，拒绝千篇一律的徽章堆砌。

![ProfileCraft 对 github.com/PerrinYong 的桌面深色、桌面浅色、移动深色、移动浅色四态 Playwright 实测渲染拼图](./assets/four-mode-render-showcase.png)

*上图：由 `render_profile.mjs` 对线上真实主页 [github.com/PerrinYong](https://github.com/PerrinYong) 自动采集的四态渲染快照（`desktop-dark`、`desktop-light`、`mobile-dark`、`mobile-light`），同步检测破图、移动端横向溢出、标题纵坐标与亮暗主题对比度。*

> **在线画廊与收藏备查**：可直接浏览 **[四态渲染交互展示页 (`perrinyong.github.io/profile-craft`)](https://perrinyong.github.io/profile-craft/)**；计划后续整理 GitHub 主页或个人作品集时，欢迎先点右上角 ⭐ **[Star 收藏本工具包](https://github.com/PerrinYong/profile-craft)**。

## 为什么不做另一个「主页徽章生成器」？

GitHub 上大多数主页工具都在生成同质化的统计卡片、连续提交火焰图与动态打字横幅——不仅千人一面，而且极易因第三方外部卡片服务宕机而满屏破图。ProfileCraft 解决的是另一件事：**把真实的工程代表作与技术主线，收敛成经得起手机窄屏、深浅色切换与同行审视的高信噪比名片。**

| 方案路线 | 典型产出 | 常见翻车问题 | ProfileCraft 的做法 |
| --- | --- | --- | --- |
| **统计卡片 / 徽章生成器**（自动统计卡片、奖杯墙、访客计数器） | 各类动态数值徽章与装饰条 | 视觉噪音极高、毫无个人辨识度、第三方 SVG 服务挂掉即破图 | 自动识别并预警模板化挂件噪音，聚焦 **可核验的代表作证据与清晰导览** |
| **固定审美作品集模板** | 套用他人现成视觉外壳 | 抹掉作者真实工程气质，为填满模板槽位被迫凑水文 | 先建立 **证据简报（Identity → Promise → Proof → Action）**，再匹配版式与 SVG 结构 |
| **纯源码盲改 Markdown** | 只在编辑器里看 `.md` 源码 | 手机端 SVG 字号小到无法阅读、暗色模式下深色图标隐身、锚点失效 | 用 Playwright 在 **4 种真实视口与主题条件**（`1440px` / `390px` × `dark` / `light`）下实测截图并输出结构化诊断 JSON |

本项目诞生于一次真实的 GitHub 主页多轮重构实战：AI 生成的大图缺乏真实感、抽象的章节命名拉高阅读理解成本、精美的宽屏 SVG 在手机上字小如蚁、居中长文造成大片凌乱留白。最终沉淀下来的不是某一张固定模板，而是一套可复用的 **「定位 → 证据 → 排版 → 四态实测收敛」** 工程方法。

## 四种快速使用方式

### 1. 作为 Claude Code Skill 安装

```bash
git clone https://github.com/PerrinYong/profile-craft.git
mkdir -p ~/.claude/skills
cp -R profile-craft/skill/design-personal-profile ~/.claude/skills/
```

### 2. 在 OpenCode 或通用 Agent Skill 环境中使用

将 `skill/design-personal-profile` 复制到项目的 `.opencode/skills/`（或全局 skills 目录），向 Agent 发送指令：

```text
使用 design-personal-profile 审计我的 GitHub Profile README，保留全部真实事实，修复暗色/亮色主题与移动端排版问题，并通过 Playwright 四态渲染完成验收。
```

### 3. 作为 OpenAI Codex Skill 安装

```bash
cp -R profile-craft/skill/design-personal-profile ~/.codex/skills/
```

在 Codex 中通过 `$design-personal-profile` 显式调用。

### 4. 独立命令行直接运行（无需依赖任何 AI Agent）

对本地 `README.md` 执行结构、项目简介字数、模板挂件噪音、`alt` 文本及隐私路径泄露审计：

```bash
python skill/design-personal-profile/scripts/audit_profile.py README.md
python skill/design-personal-profile/scripts/verify_links.py README.md
```

对任意线上 GitHub 主页或个人网站执行四态真实渲染与版式巡检：

```bash
npm ci
npx playwright install chromium
node skill/design-personal-profile/scripts/render_profile.mjs \
  https://github.com/USERNAME \
  --out-dir profile-report
```

渲染器会自动生成 `desktop-dark.png`、`desktop-light.png`、`mobile-dark.png`、`mobile-light.png` 与 `report.json`（包含破图清单、横向滚动溢出判定、各级标题高度坐标），一旦发现破图或溢出即返回非零退出码，可直接接入 CI。

## 包含的核心资产

- **可即装即用的 `design-personal-profile` Agent Skill**（`SKILL.md` 与按需加载参考库）
- **静态结构与隐私安全审计脚本**（`audit_profile.py`，支持 `--strict` 严格门禁）
- **页内锚点、本地资源与外链校验器**（`verify_links.py`）
- **Playwright 四态真实渲染检查器**（`render_profile.mjs`）
- **真实重构复盘档案与精选案例库**（含被推翻的方案与取舍边界 [`perrinyong-case-study.md`](skill/design-personal-profile/references/perrinyong-case-study.md)）
- **开箱模板**：定位简报模板、评审记录表、README 骨架、双主题 SVG 起步模板与 GitHub Actions 工作流

关于作者的更多跨平台软件工程、可靠 Agent 系统与公开知识网络实践，可延伸阅读 [石心（Perrin Yong）的个人博客与知识网络 perrinyong.com](https://perrinyong.com/profile/)。

## 本地测试与自检

```bash
python -m unittest discover -s tests -v
python skill/design-personal-profile/scripts/verify_links.py README.md
python skill/design-personal-profile/scripts/audit_profile.py README.md --strict
```

## 关联工具与支持

- **[PerrinYong/jops-for-jenkins](https://github.com/PerrinYong/jops-for-jenkins)**：面向 AI Agent 的 Jenkins CI/CD 工程 Skill 与零依赖 Go CLI `jops`（[设计文章刊载于 `jenkins.io/blog` 官方博客](https://www.jenkins.io/blog/2026/12/23/why-ai-agents-still-need-jenkins/)）。
- **[CrewBeeLab/CrewBee](https://github.com/CrewBeeLab/CrewBee)**：面向 OpenCode 起步的可复用多 Agent Team 资产与独立审查系统。
- **[PerrinYong/awesome-cli-for-agents](https://github.com/PerrinYong/awesome-cli-for-agents)**：精选 87 个面向 AI Coding Agent 的低 Token 命令行工具、无头微引擎与输出压缩器（附[在线可筛选目录](https://perrinyong.github.io/awesome-cli-for-agents/)）。
- 如果 ProfileCraft 帮你理清了个人主页结构或排查了深浅色/移动端排版问题，欢迎点亮右上角 ⭐ **[GitHub Star](https://github.com/PerrinYong/profile-craft)** 支持项目持续迭代。

## 开源协议

MIT License，详见 [LICENSE](LICENSE)。
