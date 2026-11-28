# thesis-retrieval · 论文检索

一个给 AI 助手用的「中文学术文献检索 + 题录整理」技能包。默认用浏览器打开 [PubScholar 公益学术平台](https://pubscholar.cn)（中科院建设）检索，把结果页的题录整理成 CSV；同时支持 OpenSign（清华 OA 平台）和国家哲学社会科学文献中心。

## 它能做什么

- 给一个主题，自动在 PubScholar 检索框里检索，回显检索式（如 TS=专项转移支付 AND TS=基本公共服务均等化）
- 向下滚动加载更多条目，抓取题名、作者、刊名、年卷期页、关键词、摘要首句、原文链接
- 解析成结构化题录表，交给 Excel / CSV 直接用
- 社科方向可切到 NCPSSD，外文 OA 可切到 OpenSign
- 输出规范：题录清单、GB/T 7714 参考文献、可下载 PDF 归档

## 安装

1. 下载本仓库（Code → Download ZIP，或 git clone）
2. 把里面的 cn-literature-search 整个文件夹放到你的用户技能目录，文件夹名不要改：

Windows: C:\Users\<你的用户名>\AppData\Local\Doubao\User Data\Default\.doubao\agent_mode\workspace\.user_skills\
macOS/Linux: <对应路径>/agent_mode/workspace/.user_skills/

3. 重启客户端，技能列表里会出现 cn-literature-search
4. 之后直接说“查文献 / 帮我找参考文献 / 检索这个主题”，就会触发

## 依赖与限制

- 需要浏览器自动化能力：技能靠 computer_use_tool 驱动真实浏览器，只在桌面端（Windows / macOS）可用；手机端、纯云主机环境无法运行。
- 检索不需要登录：PubScholar 免登录即可检索；下载全文、个人书架、AI 精读才需要登录，技能会在需要时把登录界面交回给你操作。
- 国家哲学社会科学文献中心会返回 403：这是站点按出口 IP 的风控，不是账号问题，处理方式见 references/platform-notes.md。
- 结果页没有分页按钮：靠向下滚动懒加载，一次约多加载 5 条，技能里写了滚动节奏。

## 目录结构

cn-literature-search/
  SKILL.md                     主流程：六步检索、检索式、选源、输出规范
  references/
    platform-notes.md          三家平台细节、403 处理、字段样式、实测数据
    journals-finance.md        财政/税收/经济类中文刊与检索式模板
  scripts/
    parse_records.py           结果页文本 -> 题录 CSV

## 用法示例

- “查文献：专项转移支付 基本公共服务均等化，要近五年的”
- “这个主题有哪些研究，出一份题录表”
- “帮我把这 10 篇做成 GB/T 7714 参考文献”

实测样例：专项转移支付 基本公共服务均等化 → 命中 65 条，抓取 50 条，全部带维普链接，年份覆盖 2011-2026。
