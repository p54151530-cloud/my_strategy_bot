import streamlit as st
import math

# 網頁配置與風格
st.set_page_config(page_title="夏娃 3+2 策略指揮中心", layout="wide")
st.title("🏆 大哥的 3+2 終極策略導航")

# --- 側邊欄：共同規則控管 ---
st.sidebar.header("🛡️ 環境與風控防線")
event_safe = st.sidebar.toggle("避開 NFP/Fed/CPI 前後4H", value=True)
top_10 = st.sidebar.toggle("限定市值前 10 大標的", value=True)

st.sidebar.divider()
coin = st.sidebar.selectbox("選擇交易標的", ["BTC", "ETH", "SOL", "XRP", "ADA", "DOGE", "AVAX", "DOT", "LINK", "LTC"])
price = st.sidebar.number_input("當前市價", value=65000.0, step=0.1)
atr = st.sidebar.number_input("ATR (14) 指標值", value=1200.0, step=0.1)

# --- 主界面：策略導航 ---
st.header("🎮 戰術操作台")
tab1, tab2, tab3, tab4, tab5 = st.tabs([
    "現貨#1: EMA 2.0", "現貨#2: 半神 3.0", "現貨#3: Martin日線", "合約#1: 4H順勢", "合約#2: 4H追蹤"
])

# --- 1. EMA 大作戰 2.0 ---
with tab1:
    st.subheader("🚜 趨勢推土機 (EMA 2.0)")
    c1, c2, c3 = st.columns(3)
    with c1:
        ema_status = st.checkbox("EMA 150 > 200 且 200斜率連續3根遞增")
    with c2:
        rsi_14 = st.slider("RSI (14)", 0, 100, 50, key="rsi_ema")
    with c3:
        vol_check = st.checkbox("成交量 > 20均量的 80%")
    
    if ema_status and 40 < rsi_14 < 55 and vol_check and event_safe and top_10:
        st.success("✅ 符合進場條件！")
        st.info(f"🚩 初始停損 (進場價-2xATR): {price - 2*atr}")
        st.write(f"🎯 TP1 (15%減倉): {price * 1.15}")
    else:
        st.warning("⏳ 等待共振訊號：確認 Stage 2 與 RSI 安全區。")

# --- 2. 半神 3.0 ---
with tab2:
    st.subheader("🎯 半神狙擊手 (MACD 1.5x過濾)")
    m1, m2, m3 = st.columns(3)
    with m1:
        adx_val = st.number_input("ADX 指標 (< 25)", value=20.0)
    with m2:
        macd_v1 = st.number_input("MACD 第一波谷能量", value=100.0)
    with m3:
        macd_v2 = st.number_input("MACD 第二波谷能量", value=50.0)
    
    ratio = macd_v1 / macd_v2 if macd_v2 != 0 else 0
    if adx_val < 25 and ratio >= 1.5:
        st.success(f"🔥 強烈狙擊訊號！能量比值: {ratio:.2f}x (符合 > 1.5x)")
        st.info(f"🚩 初始停損 (進場價-1.5xATR): {price - 1.5*atr}")
    else:
        st.error(f"❌ 能量差過濾失敗 (目前比值: {ratio:.2f}x)")

# --- 3. Martin 日線 ---
with tab3:
    st.subheader("📈 日線趨勢穩健流")
    m_ema = st.checkbox("EMA 20 > 50 (多頭排列)")
    m_dist = st.number_input("價格距離 EMA 20 (%)", value=2.0)
    if m_ema and m_dist < 3.0:
        st.success("✅ 符合空間回調進場點")
        st.info(f"🚩 初始停損 (EMA 50 下方 1%): 依盤面手動設定")
    else:
        st.write("目前非回調區，請耐心等待。")

# --- 4. 合約 4H 順勢 ---
with tab4:
    st.subheader("⚔️ 4H 趨勢順勢 (Vegas)")
    vegas = st.checkbox("價格在 Vegas 通道上方且獲得支撐")
    rsi_4h = st.slider("RSI (14)", 0, 100, 50, key="rsi_4h")
    if vegas and 45 < rsi_4h < 60:
        st.success("✅ 合約進場！3x 槓桿，初始開倉 20 USDT")
        st.warning(f"🚩 固定停損 (-5%): {price * 0.95}")

# --- 5. 合約 4H 追蹤 ---
with tab5:
    st.subheader("🌀 4H 趨勢追蹤 (Fib + CVD)")
    fib_hit = st.checkbox("觸碰 Fib 0.618 ~ 0.705 區間")
    cvd_up = st.selectbox("CVD 斜率方向", ["向上 (買盤強)", "向下 (砸盤)", "持平"])
    if fib_hit and "向上" in cvd_up:
        st.success("🔥 空間與量價共振！")

# --- 加倉與移動止損判定 ---
st.divider()
st.header("💰 持倉狀態管理")
profit_now = st.number_input("當前獲利 (%)", value=0.0)
if profit_now >= 5.0:
    st.warning("⚠️ 觸發保本規則：請立刻將止損移至 成本價 + 0.5%")
    st.info("若 1D 週期出現強烈訊號，可執行 25 USDT 內的加倉。")
