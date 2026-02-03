import streamlit as st
import json
from datetime import date
import os

# --- 設定 ---
DATA_FILE = "cleaning_data.json"

# 初期データ（ファイルがない場合に作成される）
DEFAULT_TARGETS = {
    "洗濯槽": {"emoji": "🧺", "last_cleaned": "2026-01-01"},
    "製氷機": {"emoji": "🧊", "last_cleaned": "2026-01-01"}
}

# --- データの読み込み・保存機能 ---
def load_data():
    if os.path.exists(DATA_FILE):
        try:
            with open(DATA_FILE, "r", encoding="utf-8") as f:
                return json.load(f)
        except:
            return DEFAULT_TARGETS
    return DEFAULT_TARGETS

def save_data(data):
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=4)

# --- アプリのレイアウト設定 ---
st.set_page_config(page_title="お掃除管理", page_icon="🧼", layout="centered")

# CSSでスマホ表示を最適化
st.markdown("""
    <style>
    .stButton > button { width: 100%; border-radius: 20px; }
    [data-testid="stExpander"] { border: 1px solid #eee; border-radius: 10px; }
    </style>
    """, unsafe_allow_html=True)

st.title("🧼 お掃除管理アプリ")

# セッション状態の初期化
if "data" not in st.session_state:
    st.session_state.data = load_data()

today = date.today()
st.subheader(f"📅 今日は {today.strftime('%Y年%m月%d日')}")

# --- 各項目の表示 ---
for item, info in st.session_state.data.items():
    with st.expander(f"{info['emoji']} {item}", expanded=True):
        # 日付の計算
        last_date = date.fromisoformat(info["last_cleaned"])
        days_passed = (today - last_date).days
        
        col1, col2 = st.columns([1, 1])
        with col1:
            st.metric("前回から", f"{days_passed}日")
        with col2:
            st.write(f"前回: {last_date}")

        # ステータス表示
        if days_passed >= 30:
            st.error("⚠️ そろそろ掃除しましょう！")
        else:
            st.info(f"✅ 次まであと {30 - days_passed} 日")

        # 更新ボタン
        if st.button(f"{item} を完了！", key=f"btn_{item}"):
            st.session_state.data[item]["last_cleaned"] = str(today)
            save_data(st.session_state.data)
            st.success(f"{item} の記録を更新しました！")
            st.rerun()

st.divider()
st.caption("※ GitHubにデプロイした場合、アプリがスリープすると記録がリセットされることがあります。")

