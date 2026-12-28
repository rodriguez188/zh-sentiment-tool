"""A small, dependency-free Chinese sentiment analyzer.

Version 0.1 uses a hand-built lexicon so it runs anywhere and is easy to
understand. A later version can swap in a Hugging Face transformer model
while keeping the same analyze() interface.
"""

POSITIVE_WORDS = {
    "好", "棒", "优秀", "喜欢", "爱", "开心", "高兴", "满意", "推荐",
    "精彩", "方便", "快速", "便宜", "值得", "成功", "进步", "感谢",
    "漂亮", "舒服", "有趣", "厉害", "完美", "出色", "友好", "新鲜",
}

NEGATIVE_WORDS = {
    "差", "糟糕", "讨厌", "失望", "难过", "生气", "贵", "慢", "难用",
    "失败", "问题", "错误", "无聊", "难吃", "脏", "吵", "贵死了",
    "后悔", "浪费", "崩溃", "卡", "烂", "差评", "不满", "麻烦",
}

NEGATIONS = {"不", "没", "没有", "别", "无", "非"}


def analyze(text: str) -> dict:
    """Return label, score and the matched words for a piece of text."""
    if not text or not text.strip():
        return {"label": "中性", "score": 0, "positive": [], "negative": []}

    score = 0
    positive_hits: list[str] = []
    negative_hits: list[str] = []

    # Longest words first so e.g. "贵死了" wins over "贵".
    vocabulary = sorted(POSITIVE_WORDS | NEGATIVE_WORDS, key=len, reverse=True)
    remaining = text
    for word in vocabulary:
        while word in remaining:
            index = remaining.index(word)
            # A negation right before the word flips its polarity.
            negated = index > 0 and remaining[index - 1] in NEGATIONS
            if word in POSITIVE_WORDS:
                if negated:
                    score -= 1
                    negative_hits.append("不" + word)
                else:
                    score += 1
                    positive_hits.append(word)
            else:
                if negated:
                    score += 1
                    positive_hits.append("不" + word)
                else:
                    score -= 1
                    negative_hits.append(word)
            remaining = remaining[:index] + " " * len(word) + remaining[index + len(word):]

    if score > 0:
        label = "积极"
    elif score < 0:
        label = "消极"
    else:
        label = "中性"

    return {
        "label": label,
        "score": score,
        "positive": positive_hits,
        "negative": negative_hits,
    }


if __name__ == "__main__":
    import sys

    sample = " ".join(sys.argv[1:]) or "这家店服务很好，东西便宜，我很满意！"
    result = analyze(sample)
    print(f"文本：{sample}")
    print(f"情感：{result['label']}（得分 {result['score']}）")
    print(f"积极词：{result['positive']}  消极词：{result['negative']}")
