# 海豚投研海外内容增长项目

## 1. 项目目标

将长桥海豚投研的原创投研内容转化为海外平台原生内容，分发至 Substack、LinkedIn、Reddit 三个平台，形成“选题改写 → 平台适配 → 发布前预测 → 发布后复盘 → rubric 迭代”的增长闭环，提升海豚投研在海外投资社区中的影响力，并沉淀精准海外用户。

## 2. 内容来源

- 长桥海豚投研主页：https://longbridge.com/zh-CN/profiles/2106669
- 所有使用内容均须先获得明确授权，并记录授权状态。

## 3. 授权边界

- 本项目中所有原始文章保存在 `source_articles/raw/` 目录，不得修改。
- 改写稿保存在 `drafts/`、`scripts/` 或 `platform_outputs/` 目录。
- 发布前必须确认：原文链接、授权状态、是否可全文改写、是否可引用原文链接。
- 不得编造、夸大或改变授权范围。

## 4. 目标平台

| 平台 | 定位 | 核心目标 |
|------|------|----------|
| Substack | 英文深度投研 newsletter | 订阅、收藏、转发、长期信任 |
| LinkedIn | 职业化、可快速扫读的投研观点 | impressions、comments、shares、followers |
| Reddit | 社区原生讨论 | upvotes、comments、discussion、search indexing |

## 5. 工作流

每篇文章必须经过以下流程：

```text
原文导入
→ 原文清洗
→ 核心观点提取
→ 平台适配判断
→ 生成平台版本草稿
→ 根据平台 rubric 打分
→ 发布前 blind prediction
→ 人工确认
→ 发布
→ 记录真实数据
→ T+3 复盘
→ T+7 复盘
→ 更新 rubric
```

任何一步不得跳过。

## 6. 目录说明

```text
dolphin-overseas-content-growth/
├── README.md                        # 本文件
├── source_articles/                 # 原始文章与元数据
│   ├── raw/                         # 原始文章（只读）
│   ├── cleaned/                     # 清洗后的原文
│   └── metadata/                    # 文章元数据
├── channel_rules/                   # 各平台规则与 rubric
│   ├── substack_rubric.md
│   ├── linkedin_rubric.md
│   ├── reddit_rubric.md
│   └── compliance_rules.md
├── benchmarks/                      # 平台对标样本
│   ├── substack_examples.md
│   ├── linkedin_examples.md
│   └── reddit_examples.md
├── drafts/                          # 各平台改写草稿
│   ├── substack/
│   ├── linkedin/
│   └── reddit/
├── predictions/                     # 发布前盲预测（immutable）
│   ├── substack/
│   ├── linkedin/
│   └── reddit/
├── published/                       # 发布记录
│   ├── substack/
│   ├── linkedin/
│   └── reddit/
├── metrics/                         # 数据记录表（CSV）
│   ├── substack_metrics.csv
│   ├── linkedin_metrics.csv
│   └── reddit_metrics.csv
├── retros/                          # T+3 / T+7 复盘
│   ├── substack/
│   ├── linkedin/
│   └── reddit/
└── weekly_reviews/                  # 每周复盘汇总
```

## 7. 发布前检查清单

发布前必须检查：

- [ ] 原文已保存，原始链接已保存，授权状态已记录，没有改动原文。
- [ ] 没有编造数据，没有改写错核心观点，所有数字与原文一致，不确定信息已标注。
- [ ] 使用了对应平台 rubric，已完成打分，已完成修改建议，已确认发布形式。
- [ ] 没有直接投资建议，没有夸大收益，没有确定性预测，已加入必要 disclaimer。
- [ ] blind prediction 已完成，且在发布前完成；prediction 文件已锁定，不再修改。
- [ ] 用户已确认可以发布。

## 8. 发布后复盘机制

- 发布后记录发布链接、时间、标题、平台、格式、人工修改内容。
- T+3 复盘：收集真实数据，对比预测，分析成功与失败因素。
- T+7 复盘：补充长期数据，判断是否需要更新 rubric。
- 每周输出 weekly review，汇总各平台表现、rubric 迭代建议、下周选题建议。
