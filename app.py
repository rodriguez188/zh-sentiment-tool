"""Gradio demo for Hugging Face Spaces."""

import gradio as gr

from sentiment import analyze


def predict(text: str) -> str:
    result = analyze(text)
    lines = [
        f"情感倾向：{result['label']}（得分 {result['score']}）",
        f"积极词：{'、'.join(result['positive']) or '无'}",
        f"消极词：{'、'.join(result['negative']) or '无'}",
    ]
    return "\n".join(lines)


demo = gr.Interface(
    fn=predict,
    inputs=gr.Textbox(label="输入中文文本", placeholder="例如：这部电影很精彩，我很喜欢！"),
    outputs=gr.Textbox(label="分析结果"),
    title="中文情感分析小工具",
    description="输入一段中文，判断它是积极、消极还是中性。v0.1 使用情感词典实现。",
    examples=[
        ["这家餐厅服务很好，味道也不错，值得推荐！"],
        ["等了很久，东西还难吃，太失望了。"],
        ["今天是星期一。"],
    ],
)

if __name__ == "__main__":
    demo.launch()
