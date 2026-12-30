# 中文情感分析小工具 (Chinese Sentiment Analyzer)

一个适合新手的中文情感分析小项目：输入一段中文文本，判断它是**积极、消极还是中性**，并列出命中的情感词。

- 代码仓库：GitHub [@rodriguez188](https://github.com/rodriguez188)
- 在线演示：[Hugging Face Space](https://huggingface.co/spaces/rodriguez188/zh-sentiment-tool)（[@rodriguez188](https://huggingface.co/rodriguez188)）

## 快速开始

不需要安装任何依赖即可使用核心功能：

```bash
python sentiment.py "这家店服务很好，东西便宜，我很满意！"
```

输出示例：

```
文本：这家店服务很好，东西便宜，我很满意！
情感：积极（得分 3）
积极词：['满意', '便宜', '好']  消极词：[]
```

运行网页演示（Gradio）：

```bash
pip install -r requirements.txt
python app.py
```

运行测试：

```bash
python -m pytest test_sentiment.py
```

## 原理

v0.1 使用手工整理的情感词典进行打分，并处理否定短语（如「不好」「不太好」会判为消极，「没问题」会判为积极）。词典方法简单透明，适合学习；缺点是覆盖有限、无法理解上下文。

## 路线图

- [x] v0.1 词典版情感分析 + 命令行 + Gradio 演示
- [ ] v0.2 接入 Hugging Face 中文情感模型（如 BERT 微调模型），对比两种方法的效果
- [ ] v0.3 支持批量分析（上传 CSV，输出每行情感）
- [ ] v0.4 收集真实评论做一个小型测试集，统计准确率

## Benchmark (v0.2 preparation)

`examples.jsonl` holds 36 balanced examples (12 positive / 12 negative / 12 neutral), including context-dependent cases that a word-list method is expected to miss. Run the lexicon baseline with:

```bash
python evaluate.py
```

Current lexicon result: 31/36 = 86.1%. The 5 misses are all context-dependent sentences predicted as neutral. In v0.2 the same set will be run through a Hugging Face Chinese sentiment model so the two methods can be compared on identical inputs.

## 许可证

MIT
