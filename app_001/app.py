import streamlit as st

st.set_page_config(page_title="모임 회비 관리 계산기", layout="centered")

# -----------------------------
# 기본값
# -----------------------------
DEFAULT_BILL = 100000
DEFAULT_PEOPLE = 4
DEFAULT_TIP = 10

# 입력 상태
if "bill" not in st.session_state:
    st.session_state.bill = DEFAULT_BILL
if "people" not in st.session_state:
    st.session_state.people = DEFAULT_PEOPLE
if "tip" not in st.session_state:
    st.session_state.tip = DEFAULT_TIP

# 결과 상태
if "submitted_bill" not in st.session_state:
    st.session_state.submitted_bill = DEFAULT_BILL
if "submitted_people" not in st.session_state:
    st.session_state.submitted_people = DEFAULT_PEOPLE
if "submitted_tip" not in st.session_state:
    st.session_state.submitted_tip = DEFAULT_TIP


# -----------------------------
# 함수
# -----------------------------
def calc_total(bill, tip):
    return int(round(bill * (1 + tip / 100)))

def calc_per_person(bill, people, tip):
    if people <= 0:
        return 0
    return int(round(calc_total(bill, tip) / people))

def do_submit():
    st.session_state.submitted_bill = int(st.session_state.bill_widget)
    st.session_state.submitted_people = int(st.session_state.people_widget)
    st.session_state.submitted_tip = int(st.session_state.tip_widget)

def do_clear():
    # widget state 먼저 재설정
    st.session_state.bill_widget = DEFAULT_BILL
    st.session_state.people_widget = DEFAULT_PEOPLE
    st.session_state.tip_widget = DEFAULT_TIP

    # 저장된 결과도 초기화
    st.session_state.bill = DEFAULT_BILL
    st.session_state.people = DEFAULT_PEOPLE
    st.session_state.tip = DEFAULT_TIP

    st.session_state.submitted_bill = DEFAULT_BILL
    st.session_state.submitted_people = DEFAULT_PEOPLE
    st.session_state.submitted_tip = DEFAULT_TIP


# widget 초기값 동기화
if "bill_widget" not in st.session_state:
    st.session_state.bill_widget = st.session_state.bill
if "people_widget" not in st.session_state:
    st.session_state.people_widget = st.session_state.people
if "tip_widget" not in st.session_state:
    st.session_state.tip_widget = st.session_state.tip


per_person = calc_per_person(
    st.session_state.submitted_bill,
    st.session_state.submitted_people,
    st.session_state.submitted_tip
)
total_amount = calc_total(
    st.session_state.submitted_bill,
    st.session_state.submitted_tip
)

# -----------------------------
# CSS
# -----------------------------
st.markdown("""
<style>
/* 전체 폭 */
.block-container {
    max-width: 780px !important;
    padding-top: 6px !important;
    padding-bottom: 24px !important;
}

/* Streamlit 기본 여백 조금 줄임 */
[data-testid="stHorizontalBlock"] {
    gap: 0.7rem !important;
}

/* 기본 폰트 */
html, body, [class*="css"] {
    font-family: Arial, Helvetica, sans-serif;
}

/* 제목 */
.app-title {
    text-align: center;
    font-size: 20px;
    line-height: 1.2;
    font-weight: 800;
    color: #222222;
    margin-top: 0;
    margin-bottom: 6px;
}

/* 설명 */
.app-desc {
    font-size: 12px;
    color: #666666;
    margin-bottom: 10px;
}

/* 카드 */
.ui-card {
    border: 1px solid #f0f0f0;
    border-radius: 2px;
    background: #ffffff;
    padding: 10px 10px 12px 10px;
    min-height: 206px;
}

/* 라벨 */
div[data-testid="stNumberInput"] label,
div[data-testid="stSlider"] label {
    color: #7d7d7d !important;
    font-size: 12px !important;
    font-weight: 600 !important;
    margin-bottom: 3px !important;
}

/* 입력박스 */
div[data-baseweb="input"] > div {
    border: 1px solid #efefef !important;
    border-radius: 2px !important;
    min-height: 34px !important;
    background: #ffffff !important;
    box-shadow: none !important;
}

/* 입력 텍스트 */
div[data-baseweb="input"] input {
    color: #333333 !important;
    font-size: 12px !important;
    padding-left: 2px !important;
}

/* 스텝 버튼 */
div[data-baseweb="input"] button {
    background: #fafafa !important;
    color: #888888 !important;
    border: none !important;
}

/* slider wrapper */
div[data-testid="stSlider"] {
    margin-top: 0 !important;
}

div[data-baseweb="slider"] {
    padding-top: 8px !important;
    padding-bottom: 0 !important;
    padding-left: 2px !important;
    padding-right: 2px !important;
}

/* slider 회색 track */
div[data-baseweb="slider"] > div > div:nth-child(1) {
    height: 4px !important;
    background: #e5e5e5 !important;
    border-radius: 999px !important;
}

/* slider 주황 active */
div[data-baseweb="slider"] > div > div:nth-child(2) {
    height: 4px !important;
    background: #ff8a1f !important;
    border-radius: 999px !important;
}

/* thumb */
div[role="slider"] {
    width: 12px !important;
    height: 12px !important;
    background: #ff8a1f !important;
    border: 2px solid #ff8a1f !important;
    box-shadow: none !important;
}

/* slider value bubble 숨김 */
[data-testid="stThumbValue"] {
    display: none !important;
}

/* tip 우측 숫자 박스처럼 보이게 */
.tip-value-box {
    height: 34px;
    border: 1px solid #efefef;
    border-radius: 2px;
    background: #ffffff;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 12px;
    color: #333333;
    margin-top: 23px;
}

/* 0 20 */
.tip-minmax {
    display: flex;
    justify-content: space-between;
    color: #b8b8b8;
    font-size: 10px;
    margin-top: -2px;
    margin-bottom: 10px;
    padding: 0 2px;
}

/* 결과 라벨 */
.result-label {
    color: #8a8a8a;
    font-size: 12px;
    font-weight: 600;
    margin-bottom: 4px;
}

/* 결과 박스 */
.result-box {
    height: 34px;
    border: 1px solid #f0f0f0;
    border-radius: 2px;
    background: #ffffff;
    color: #444444;
    display: flex;
    align-items: center;
    padding: 0 10px;
    font-size: 12px;
    margin-bottom: 13px;
}

/* 버튼 */
div.stButton > button {
    width: 100% !important;
    height: 39px !important;
    border-radius: 4px !important;
    font-size: 14px !important;
    font-weight: 700 !important;
    box-shadow: none !important;
}

/* Clear */
.clear-btn-wrap div.stButton > button {
    background: #eeedf3 !important;
    color: #222222 !important;
    border: 1px solid #eeedf3 !important;
}

/* Submit */
.submit-btn-wrap div.stButton > button {
    background: #ff7a1a !important;
    color: white !important;
    border: 1px solid #ff7a1a !important;
}

/* hover/focus 제거 */
div.stButton > button:hover,
div.stButton > button:active,
div.stButton > button:focus,
div.stButton > button:focus-visible {
    box-shadow: none !important;
    outline: none !important;
}

/* input focus 제거 */
input:focus,
input:active,
input:focus-visible {
    outline: none !important;
    box-shadow: none !important;
}

/* 불필요한 안내문 제거 */
[data-testid="InputInstructions"] {
    display: none !important;
}
</style>
""", unsafe_allow_html=True)

# -----------------------------
# 헤더
# -----------------------------
st.markdown('<div class="app-title">모임 회비 관리 계산기</div>', unsafe_allow_html=True)
st.markdown(
    '<div class="app-desc">총 금액, 인원 수, 팁 비율을 입력하여 1인당 부담할 금액을 계산합니다.</div>',
    unsafe_allow_html=True
)

left, right = st.columns(2)

# -----------------------------
# 왼쪽
# -----------------------------
with left:
    st.markdown('<div class="ui-card">', unsafe_allow_html=True)

    bill_val = st.number_input(
        "총 금액 (원)",
        min_value=0,
        step=1000,
        key="bill_widget"
    )

    people_val = st.number_input(
        "인원 수 (명)",
        min_value=1,
        step=1,
        key="people_widget"
    )

    tip_col1, tip_col2 = st.columns([4.5, 1.4], gap="small")
    with tip_col1:
        tip_val = st.slider(
            "팁/서비스 비율 (%)",
            min_value=0,
            max_value=20,
            key="tip_widget"
        )

    with tip_col2:
        st.markdown(
            f'<div class="tip-value-box">{tip_val}</div>',
            unsafe_allow_html=True
        )

    st.markdown('<div class="tip-minmax"><span>0</span><span>20</span></div>', unsafe_allow_html=True)

    c1, c2 = st.columns(2, gap="small")
    with c1:
        st.markdown('<div class="clear-btn-wrap">', unsafe_allow_html=True)
        clear_clicked = st.button("Clear", use_container_width=True)
        st.markdown('</div>', unsafe_allow_html=True)

    with c2:
        st.markdown('<div class="submit-btn-wrap">', unsafe_allow_html=True)
        submit_clicked = st.button("Submit", use_container_width=True)
        st.markdown('</div>', unsafe_allow_html=True)

    st.markdown('</div>', unsafe_allow_html=True)

# -----------------------------
# 오른쪽
# -----------------------------
with right:
    st.markdown('<div class="ui-card">', unsafe_allow_html=True)

    st.markdown('<div class="result-label">1인당 금액 (원)</div>', unsafe_allow_html=True)
    st.markdown(f'<div class="result-box">{per_person}</div>', unsafe_allow_html=True)

    st.markdown('<div class="result-label">팁 포함 총 금액 (원)</div>', unsafe_allow_html=True)
    st.markdown(f'<div class="result-box">{total_amount}</div>', unsafe_allow_html=True)

    st.markdown('</div>', unsafe_allow_html=True)

# -----------------------------
# 버튼 이벤트
# -----------------------------
if submit_clicked:
    do_submit()
    st.rerun()

if clear_clicked:
    do_clear()
    st.rerun()