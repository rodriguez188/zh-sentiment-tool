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
