# =============================================================
#  [메인 페이지]  담당: 팀장
#  실행 방법:  python -m streamlit run app.py
#
#  팀장은 아래 "✏️ 여기만 바꾸세요" 부분의 글자만 바꾸면 됩니다.
# =============================================================
from pathlib import Path

import streamlit as st

# ✏️ 여기만 바꾸세요 ------------------------------------------

# 1) 앱 이름과 한 줄 소개
PROJECT_TITLE = "🍽️ MICHELIN GUIDE BUSAN · 맛집 지도 & 데이터 분석"
ONE_LINE = "부산 미쉐린 가이드 선정 식당 55곳의 별점·가격대·상세 위치를 인터랙티브 지도로 탐색하고, 음식 분류별 비중을 원그래프와 수치 데이터로 분석하는 웹 대시보드입니다."

# 2) 목표 한 문장 (누가 / 무엇을 하려고 / 이 앱을 쓰나요?)
GOAL = "부산 시민과 관광객이 / 별점·가격대·지역 조건에 맞는 미슐랭 식당을 지도에서 쉽게 찾고, 음식 분류별 분포를 수치로 비교하려고 / 이 앱을 씁니다."

# 3) 팀원 소개: (역할, 이름, 학과, 담당 페이지) -> 실제 팀원 이름과 학과로 수정하세요
TEAM = [
    ("팀장", "신태환", "불어불문학과", "메인 페이지"),
    ("팀원", "권도영", "불어불문학과", "📍 미슐랭 식당 위치 지도"),
    ("팀원", "신지환", "미디어커뮤니케이션", "🥧 음식 분류별 원그래프 & 수치 분석"),
]

# 4) 페이지 목록: (파일 경로, 아이콘, 메뉴에 보일 이름, 이 페이지에서 할 수 있는 것)
PAGES = [
    ("pages/1_michelin_map.py", "📍", "미슐랭 식당 위치 지도", "CSV 업로드 후 행정구·별점·가격대·식당명으로 필터링하고, 지도 핀 클릭 시 별점과 기본정보 카드를 확인합니다."),
    ("pages/2_michelin_category.py", "🥧", "음식 분류별 수치 분석", "CSV 업로드 후 한식·양식·일식·중식 비율을 도넛 원그래프와 등급점수·가격수치 표로 비교합니다."),
]

# 5) 데이터 출처 (데이터 이름과 어디서 받았는지)
DATA_SOURCES = [
    "부산 미슐랭 가이드 식당 데이터 (busan_michelin_restaurants-v3.csv) · 미쉐린 가이드 부산 및 부산관광포털 비짓부산 기준 정리",
]

# ------------------------------------------------------------


def inject_custom_css():
    st.markdown(
        """
        <style>
        .hero-banner {
            background: linear-gradient(135deg, #1E1E24 0%, #7A1622 65%, #BD2333 100%);
            padding: 2rem 2.2rem;
            border-radius: 16px;
            color: #FFFFFF;
            margin-bottom: 1.5rem;
            box-shadow: 0 10px 25px rgba(189, 35, 51, 0.18);
        }
        .hero-badge {
            display: inline-block;
            background: rgba(255, 255, 255, 0.16);
            border: 1px solid rgba(255, 255, 255, 0.32);
            padding: 4px 12px;
            border-radius: 999px;
            font-size: 0.82rem;
            font-weight: 600;
            letter-spacing: 0.04em;
            margin-bottom: 0.7rem;
        }
        .hero-title {
            font-size: 2.05rem;
            font-weight: 800;
            margin: 0 0 0.5rem 0;
            line-height: 1.25;
        }
        .hero-sub {
            font-size: 1.02rem;
            color: rgba(255, 255, 255, 0.9);
            margin: 0;
            line-height: 1.6;
        }
        .stat-card {
            background: #FFFFFF;
            border: 1px solid #EAECEF;
            border-top: 4px solid #BD2333;
            border-radius: 12px;
            padding: 1.1rem 1.2rem;
            text-align: center;
            box-shadow: 0 4px 12px rgba(0, 0, 0, 0.04);
        }
        .stat-num {
            font-size: 1.75rem;
            font-weight: 800;
            color: #1E1E24;
            margin: 0.2rem 0;
        }
        .stat-label {
            font-size: 0.88rem;
            color: #666;
            font-weight: 600;
        }
        .page-card {
            background: #F9FAFB;
            border: 1px solid #E5E7EB;
            border-left: 5px solid #BD2333;
            border-radius: 12px;
            padding: 1.1rem 1.3rem;
            margin-bottom: 0.8rem;
        }
        </style>
        """,
        unsafe_allow_html=True,
    )


def show_header():
    inject_custom_css()
    st.markdown(
        f"""
        <div class="hero-banner">
            <div class="hero-badge">⭐ MICHELIN GUIDE BUSAN DATA EXPLORER</div>
            <div class="hero-title">{PROJECT_TITLE}</div>
            <p class="hero-sub">{ONE_LINE}</p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    c1, c2, c3, c4 = st.columns(4)
    stats = [
        ("전체 등재 식당", "55곳", "부산 10개 행정구"),
        ("⭐ 미쉐린 1스타", "4곳", "그린 스타 1곳 포함"),
        ("😋 빕 구르망", "20곳", "합리적 가격의 훌륭한 음식"),
        ("🍽️ 선정 레스토랑", "31곳", "미쉐린 공식 추천 맛집"),
    ]
    for col, (label, num, sub) in zip([c1, c2, c3, c4], stats):
        with col:
            st.markdown(
                f"""
                <div class="stat-card">
                    <div class="stat-label">{label}</div>
                    <div class="stat-num">{num}</div>
                    <div style="font-size: 0.78rem; color: #888;">{sub}</div>
                </div>
                """,
                unsafe_allow_html=True,
            )

    st.write("")
    st.info(f"🎯 **프로젝트 목표**  \n{GOAL}")


def show_team():
    st.subheader("👥 팀원 소개")
    rows = [
        {"역할": role, "이름": name, "학과": major, "담당": page}
        for role, name, major, page in TEAM
    ]
    st.dataframe(rows, hide_index=True, use_container_width=True)


def show_pages():
    st.subheader("🗂️ 페이지 구성 및 사용 방법")
    st.caption("왼쪽 사이드바에서 페이지를 선택한 뒤, 상단 업로드 칸에 `busan_michelin_restaurants-v3.csv` 파일을 넣어주세요.")
    for _, icon, name, desc in PAGES:
        st.markdown(
            f"""
            <div class="page-card">
                <div style="font-size: 1.08rem; font-weight: 700; color: #1E1E24; margin-bottom: 4px;">
                    {icon} {name}
                </div>
                <div style="font-size: 0.93rem; color: #4B5563;">{desc}</div>
            </div>
            """,
            unsafe_allow_html=True,
        )


def show_sources():
    st.subheader("📚 데이터 출처")
    for src in DATA_SOURCES:
        st.markdown(f"- {src}")


def home():
    show_header()
    show_team()
    show_pages()
    show_sources()


# ---------------- 여기부터는 바꾸지 마세요 ----------------
def main():
    st.set_page_config(page_title="부산 미슐랭 가이드 맛집 지도 & 분석", page_icon="🍽️", layout="wide")
    here = Path(__file__).resolve().parent
    menu = [st.Page(home, title="메인 홈", icon="🏠", default=True)]
    for path, icon, name, _ in PAGES:
        if (here / path).exists():
            menu.append(st.Page(path, title=name, icon=icon))
        else:
            st.sidebar.warning(f"파일이 없어요: {path}")
    st.navigation(menu).run()


main()
