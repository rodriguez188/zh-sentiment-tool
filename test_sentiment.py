from sentiment import analyze


def test_positive():
    assert analyze("服务很好，我很满意")["label"] == "积极"


def test_negative():
    assert analyze("太难吃了，很失望")["label"] == "消极"


def test_neutral():
    assert analyze("今天是星期一")["label"] == "中性"


def test_negation_flips_positive():
    assert analyze("这个东西不好")["label"] == "消极"


def test_empty():
    assert analyze("")["label"] == "中性"


def test_common_positive_phrase():
    result = analyze("今天天气不错")
    assert result["label"] == "积极"
    assert "不错" in result["positive"]


def test_negation_with_adverb_flips_positive():
    result = analyze("服务不太好")
    assert result["label"] == "消极"
    assert "不太好" in result["negative"]
    assert analyze("不太满意")["label"] == "消极"


def test_negated_negative_keeps_phrase():
    result = analyze("质量没问题，价格不贵")
    assert result["label"] == "积极"
    assert "没问题" in result["positive"]
