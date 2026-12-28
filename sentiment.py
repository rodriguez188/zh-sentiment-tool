"""A small, dependency-free Chinese sentiment analyzer.

Version 0.1 uses a hand-built lexicon so it runs anywhere and is easy to
understand. A later version can swap in a Hugging Face transformer model
while keeping the same analyze() interface.
"""

POSITIVE_WORDS = {
    "好", "棒", "优秀", "喜欢", "爱", "开心", "高兴", "满意", "推荐",
    "精彩", "方便", "快速", "便宜", "值得", "成功", "进步", "感谢",
    "漂亮", "舒服", "有趣", "厉害", "完美", "出色", "友好", "新鲜",
    "不错", "好吃",
}

NEGATIVE_WORDS = {
    "差", "糟糕", "讨厌", "失望", "难过", "生气", "贵", "慢", "难用",
    "失败", "问题", "错误", "无聊", "难吃", "脏", "吵", "贵死了",
    "后悔", "浪费", "崩溃", "卡", "烂", "差评", "不满", "麻烦",
}

NEGATIONS = {"不", "没", "没有", "别", "无", "非"}

# Negation phrases that may sit right before a sentiment word, longest
# first. Includes common adverb forms such as "不太好" (not very good),
# where the negation is not immediately adjacent to the sentiment word.
NEGATION_PREFIXES = (
    "不怎么", "没那么", "不太", "不很", "不真", "没有",
    "不", "没", "别", "无", "非",
)


def _negation_prefix(text: str, index: int) -> str:
    """Return the negation phrase ending at index, or '' if there is none."""
    for prefix in NEGATION_PREFIXES:
        start = index - len(prefix)
        if start >= 0 and text[start:index] == prefix:
            return prefix
    return ""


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
            # A negation before the word flips its polarity. The phrase
            # itself is kept in the hit list, e.g. "不太好" or "没问题".
            prefix = _negation_prefix(remaining, index)
            hit = prefix + word if prefix else word
            if (word in POSITIVE_WORDS) != bool(prefix):
                score += 1
                positive_hits.append(hit)
            else:
                score -= 1
                negative_hits.append(hit)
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
