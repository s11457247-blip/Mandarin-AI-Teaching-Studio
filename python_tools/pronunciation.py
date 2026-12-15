
import streamlit as st

st.set_page_config(
    page_title="華語發音糾錯教練",
    page_icon="🗣️",
    layout="centered"
)

st.markdown("""
<style>
.stApp {
    background-color: #eef7ff;
}
h1, h2, h3 {
    color: #347eae;
}
.stButton>button {
    background-color: #65afe3;
    color: white;
    border-radius: 8px;
    border: none;
}
</style>
""", unsafe_allow_html=True)

st.title("🗣️ 華語 AI 發音糾錯教練")
st.write("協助教師記錄二語學習者的發音問題，規劃糾音教學與練習。")

st.info("本工具依照教師輸入的發音觀察提供教學建議，目前不會直接辨識或分析錄音。")

st.header("一、學習者資料")

learner = st.text_input("學習者母語", "越南語")
level = st.selectbox(
    "華語程度",
    ["初級", "中級", "高級"]
)

st.header("二、發音問題")

word = st.text_input("練習詞語", placeholder="例如：知道")
target = st.text_input("正確發音／拼音", placeholder="例如：zhī dào")

error_type = st.selectbox(
    "觀察到的偏誤類型",
    [
        "聲母錯誤",
        "韻母錯誤",
        "聲調錯誤",
        "送氣與不送氣混淆",
        "平翹舌音混淆",
        "前鼻音與後鼻音混淆",
        "其他"
    ]
)

observation = st.text_area(
    "教師觀察紀錄",
    placeholder="例如：學生將「知」讀成接近「資」的音。"
)

st.header("三、糾音教學建議")

if st.button("產生糾音建議"):
    if not word.strip() or not target.strip():
        st.warning("請先填寫練習詞語與正確發音。")
    else:
        st.subheader("📌 學習者問題整理")
        st.write(f"學習者母語：{learner}")
        st.write(f"華語程度：{level}")
        st.write(f"練習詞語：{word}")
        st.write(f"目標發音：{target}")
        st.write(f"偏誤類型：{error_type}")
        st.write(f"教師觀察：{observation or '尚未提供'}")

        st.subheader("📖 教學建議")

        suggestions = {
            "聲母錯誤": [
                "先示範正確聲母的發音位置與發音方法。",
                "利用聽辨活動比較正確音與學生常見偏誤音。",
                "從單音節練習逐步進入詞語與句子。"
            ],
            "韻母錯誤": [
                "引導學生觀察嘴形、舌位與開口程度。",
                "進行相近韻母的聽辨與模仿。",
                "搭配詞語練習，確認韻母是否穩定。"
            ],
            "聲調錯誤": [
                "使用手勢或聲調曲線呈現音高變化。",
                "先練習單字聲調，再進行雙音節詞語練習。",
                "利用最小對立詞進行聲調辨識。"
            ],
            "送氣與不送氣混淆": [
                "示範送氣與不送氣的氣流差異。",
                "可用紙片或手掌感受送氣強弱。",
                "練習成對音節，再放入詞語中。"
            ],
            "平翹舌音混淆": [
                "示範舌尖位置與舌頭姿勢。",
                "先分別練習平舌音與翹舌音。",
                "透過最小對立詞進行聽辨與發音練習。"
            ],
            "前鼻音與後鼻音混淆": [
                "示範前鼻音與後鼻音的發音部位差異。",
                "先進行單韻母與鼻音韻尾的組合練習。",
                "利用詞語對比加強辨音能力。"
            ],
            "其他": [
                "先記錄學生實際發音表現。",
                "確認偏誤是否穩定出現，再選擇適當練習。",
                "透過聽辨、模仿與口語表達進行追蹤。"
            ]
        }

        for item in suggestions[error_type]:
            st.write("• " + item)

        st.subheader("✏️ 課堂練習設計")
        st.write(f"1. 教師示範目標音：{target}")
        st.write(f"2. 學生跟讀練習：{word}")
        st.write("3. 學生進行聽辨與辨音活動。")
        st.write("4. 將目標詞語放入生活情境句子中練習。")
        st.write("5. 教師再次觀察並記錄發音表現。")

        st.success("糾音教學建議已產生！")

st.divider()
st.caption("華語 AI 智慧備課系統｜發音糾錯教練")
