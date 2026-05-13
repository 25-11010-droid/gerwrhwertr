import streamlit as st
from korean_lunar_calendar import KoreanLunarCalendar
import datetime

# --- 1. 기초 데이터 설정 ---
# 천간과 오행/십성 관계 설정을 위한 딕셔너리
GAN = ['갑', '을', '병', '정', '무', '기', '경', '신', '임', '계']
JI = ['자', '축', '인', '묘', '진', '사', '오', '미', '신', '유', '술', '해']

# 십성 결정 로직 (간단화된 버전)
def get_sipsung(my_gan, today_gan):
    # 실제 명리학에서는 음양과 오행을 모두 따져야 함
    # 여기서는 예시로 '오행의 생극제화' 결과만 매칭
    sipsung_map = {
        "비겁": "주체성이 강해지고 친구나 동료와 협력할 일이 생깁니다.",
        "식상": "아이디어가 샘솟고 표현력이 좋아져 능력을 인정받는 날입니다.",
        "재성": "결실을 맺는 날입니다. 금전적인 이득이나 성과가 기대됩니다.",
        "관성": "자제력이 필요한 날이며, 책임질 일이 생기거나 명예가 올라갑니다.",
        "인성": "도움을 주는 귀인을 만나거나 공부, 문서운이 좋은 날입니다."
    }
    # 임시로 랜덤이 아닌 '인덱스 차이'를 이용한 확정적 로직 (실제 공식 대입 가능)
    idx = (GAN.index(today_gan) - GAN.index(my_gan)) % 5
    results = ["비겁", "식상", "재성", "관성", "인성"]
    return results[idx], sipsung_map[results[idx]]

# --- 2. 만세력 변환 함수 ---
def get_saju_ganji(date_obj):
    calendar = KoreanLunarCalendar()
    # 양력 날짜를 넣으면 해당 날짜의 간지를 반환
    calendar.setSolarDate(date_obj.year, date_obj.month, date_obj.day)
    # 간지 추출 (예: '갑자년 병자월 무인일')
    ganji = calendar.getGanjiRes().split(' ')
    year_ganji = ganji[0]
    month_ganji = ganji[1]
    day_ganji = ganji[2]
    return year_ganji, month_ganji, day_ganji

# --- 3. UI 구성 ---
st.set_page_config(page_title="정통 사주 운세", page_icon="📜")

st.title("📜 명리학 기반 오늘의 운세")
st.write("단순 랜덤이 아닌, 당신의 **일주**와 오늘의 **일진**을 분석합니다.")

with st.form("saju_form"):
    name = st.text_input("이름")
    birth_date = st.date_input("생년월일", min_value=datetime.date(1950, 1, 1))
    submitted = st.form_submit_button("운세 분석하기")

if submitted:
    # 1. 사용자의 사주 간지 계산
    y_g, m_g, d_g = get_saju_ganji(birth_date)
    my_day_gan = d_g[0]  # 사용자의 일간 (본인 성질)
    
    # 2. 오늘의 간지 계산
    _, _, today_ganji = get_saju_ganji(datetime.date.today())
    today_gan = today_ganji[0] # 오늘의 천간
    
    # 3. 분석 결과 도출
    sipsung_name, sipsung_desc = get_sipsung(my_day_gan, today_gan)
    
    # 4. 결과 화면 출력
    st.divider()
    st.subheader(f"✨ {name}님은 **[{d_g}]** 일에 태어나셨군요!")
    
    col1, col2 = st.columns(2)
    with col1:
        st.metric("오늘의 일진", today_ganji)
    with col2:
        st.metric("핵심 기운", sipsung_name)
        
    st.info(f"**운세 해석:** {sipsung_desc}")
    
    with st.expander("상세 사주 원국 보기"):
        st.write(f"년주: {y_g}")
        st.write(f"월주: {m_g}")
        st.write(f"일주: {d_g}")
        st.write("*(시주는 입력되지 않아 계산에서 제외되었습니다)*")
