
import streamlit as st

st.set_page_config(
    page_title="華語閱讀理解教材生成器",
    page_icon="📖",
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

st.title("📖 華語 AI 閱讀理解教材生成器")
st.write("依照學生程度與主題，設計華語閱讀教材與理解練習。")

st.info("本版本會依照輸入條件產生教材草稿，教師可再檢查內容與答案。")

st.header("一、設定教材")

topic = st.text_input(
    "閱讀主題",
    placeholder="例如：台灣夜市、我的一天、環保生活"
)

level = st.selectbox(
    "學生程度",
    ["初級", "中級", "高級"]
)

length = st.selectbox(
    "文章長度",
    ["短篇（約100字）", "中篇（約200字）", "長篇（約350字）"]
)

question_count = st.slider(
    "理解題目數量",
    min_value=3,
    max_value=10,
    value=5
)

focus = st.multiselect(
    "練習題型",
    ["內容理解", "詞彙理解", "推論理解", "主旨理解", "是非題"],
    default=["內容理解", "詞彙理解", "主旨理解"]
)

st.header("二、文章內容")

passage = st.text_area(
    "輸入文章（可留空，先建立教材規劃）",
    height=180,
    placeholder="可以貼上教師已經準備好的閱讀文章。"
)

st.header("三、教材生成")

if st.button("產生閱讀教材"):
    if not topic.strip():
        st.warning("請先輸入閱讀主題。")
    else:
        if length == "短篇（約100字）":
            word_count = "約100字"
        elif length == "中篇（約200字）":
            word_count = "約200字"
        else:
            word_count = "約350字"

        st.subheader("📚 教材設定")
        st.write(f"主題：{topic}")
        st.write(f"程度：{level}")
        st.write(f"文章長度：{word_count}")
        st.write(f"題目數量：{question_count}")
        st.write("題型：" + "、".join(focus))

        st.subheader("📖 閱讀文章")

        if passage.strip():
            st.write(passage)
        else:
            st.write(
                f"【文章撰寫任務】請教師或 AI 依照「{topic}」"
                f"主題，撰寫一篇適合{level}學生閱讀的{word_count}文章。"
            )

        st.subheader("✏️ 閱讀理解題目設計")

        for i in range(1, question_count + 1):
            st.write(
                f"第{i}題：請根據文章設計一題"
                f"{focus[(i-1) % len(focus)] if focus else '內容理解'}題。"
            )

        st.subheader("📝 參考答案")
        st.write(
            "請根據文章內容提供每題的正確答案，"
            "並附上簡短的解題說明。"
        )

        st.subheader("🎯 教學建議")
        st.write("1. 閱讀前：介紹主題相關詞彙。")
        st.write("2. 閱讀中：引導學生找出文章關鍵資訊。")
        st.write("3. 閱讀後：進行理解問答與口語討論。")

        st.success("閱讀教材規劃已完成！")

st.divider()
st.caption("華語 AI 智慧備課系統｜閱讀理解教材生成器")
