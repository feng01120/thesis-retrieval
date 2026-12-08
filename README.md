# thesis-retrieval · 论文检索

![license](https://img.shields.io/badge/license-MIT-green)

作者：烬羽鱼（GitHub [@feng01120](https://github.com/feng01120) · 抖音 Zxcdwer0）

一个给 AI 助手用的「中文学术文献检索 + 题录整理」技能包。默认用浏览器打开 [PubScholar 公益学术平台](https://pubscholar.cn)（中科院建设）检索，把结果页题录整理成 CSV；同时支持 OpenSign（清华 OA 平台）与国家哲学社会科学文献中心。

## 能做什么

- 给一个主题，自动在 PubScholar 检索框检索，回显检索式 `TS=专项转移支付 AND TS=基本公共服务均等化`
- 向下滚动懒加载更多条目，抓取题名、作者、刊名、年卷期页、关键词、摘要首句、原文链接
- 解析成结构化题录表，CSV / Excel 直接用
- 社科方向可切 NCPSSD，外文 OA 可切 OpenSign
- 输出规范：题录清单、GB/T 7714 参考文献、可下载 PDF 归档

## 安装

1. 下载仓库（`Code` → `Download ZIP`，或 `git clone`）
2. 把 `cn-literature-search` 文件夹放进用户技能目录，文件夹名不要改：

```
Windows: C:\Users\<用户名>\AppData\Local\Doubao\User Data\Default\.doubao\agent_mode\workspace\.user_skills\
macOS/Linux: <对应路径>/agent_mode/workspace/.user_skills/
```

3. 重启客户端，技能列表出现 `cn-literature-search`
4. 之后说“查文献 / 帮我找参考文献 / 检索这个主题”即可触发

## 依赖与限制

- **需要浏览器自动化**：靠 `computer_use_tool` 驱动真实浏览器，仅桌面端（Windows / macOS）可用
- **检索免登录**：PubScholar 不登录即可检索；下载全文、个人书架才需登录，技能会把登录界面交回给你
- **NCPSSD 可能 403**：站点按出口 IP 风控，不是账号问题，处理见 `references/platform-notes.md`
- **结果页无分页按钮**：向下滚动懒加载，一次约 5 条

## 目录结构

```
cn-literature-search/
├── SKILL.md                    # 主流程：六步检索、检索式、选源、输出规范
├── references/
│   ├── platform-notes.md       # 三家平台细节、403 处理、字段样式、实测数据
│   └── journals-finance.md     # 财政/税收类中文刊与检索式模板
└── scripts/
    └── parse_records.py        # 结果页文本 → 题录 CSV
```

## 用法示例

- “查文献：专项转移支付 基本公共服务均等化，要近五年的”
- “这个主题有哪些研究，出一份题录表”
- “把这 10 篇做成 GB/T 7714 参考文献”

实测：`专项转移支付 基本公共服务均等化` → 命中 65 条，抓取 50 条，全部带维普链接，年份 2011–2026。

## 署名

作者：烬羽鱼 · GitHub [@feng01120](https://github.com/feng01120) · 抖音号 Zxcdwer0。自由使用与修改，转发请保留署名。
