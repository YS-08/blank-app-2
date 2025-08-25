# -*- coding: utf-8 -*-
# 필요한 라이브러리를 불러옵니다.
import streamlit as st
from youtube_search import YoutubeSearch
import pandas as pd

# --- 앱 구조 설계 ---

# 1. 세션 상태(Session State) 초기화
# 앱이 재실행되어도 검색 결과를 유지하기 위해 세션 상태를 사용합니다.
# 'search_keyword'와 'search_results' 두 개의 상태를 관리합니다.
if 'search_keyword' not in st.session_state:
    st.session_state.search_keyword = ''
if 'search_results' not in st.session_state:
    st.session_state.search_results = None

# 2. 앱 제목 설정
st.title("📺 SBS 최애 찾기")

# 3. 사용자 입력 받기
# 검색어를 입력받을 텍스트 상자를 만듭니다.
# 사용자가 이전에 입력한 검색어를 기억하도록 session_state 값을 사용합니다.
search_keyword = st.text_input(
    "영상 제목에 포함될 단어를 입력하세요.",
    value=st.session_state.search_keyword,
    placeholder="예: 런닝맨, 꼬꼬무, 유재석"
)

# 4. 검색 버튼 생성 및 로직 처리
# '검색' 버튼을 누르면 검색 로직이 실행됩니다.
if st.button("🔍 검색"):
    # 입력된 검색어가 있는지 확인합니다.
    if search_keyword:
        # 검색어를 세션 상태에 저장하여 다음 실행 시에도 유지되도록 합니다.
        st.session_state.search_keyword = search_keyword
        
        # 검색 중임을 사용자에게 알리기 위해 스피너(spinner)를 표시합니다.
        with st.spinner('영상을 찾고 있습니다... 잠시만 기다려주세요.'):
            try:
                # 'youtube-search-python' 라이브러리를 사용하여 검색을 수행합니다.
                # channel_id: 'UCkinYTS9IHqOEwR1Sze2JTw'는 SBS 공식 유튜브 채널의 고유 ID입니다.
                # max_results: 검색 결과의 최대 개수를 20개로 제한합니다.
                results = YoutubeSearch(search_keyword, channel_id='UCkinYTS9IHqOEwR1Sze2JTw', max_results=20).to_dict()
                
                # 검색 결과를 세션 상태에 저장합니다.
                st.session_state.search_results = results

            except Exception as e:
                # 검색 중 오류가 발생하면 에러 메시지를 표시합니다.
                st.error(f"오류가 발생했습니다: {e}")
                st.session_state.search_results = [] # 오류 발생 시 결과를 비웁니다.
    else:
        # 검색어가 입력되지 않은 경우, 알림 메시지를 표시합니다.
        st.warning("검색어를 입력해주세요.")
        st.session_state.search_results = None # 검색어가 없으므로 결과 상태를 초기화합니다.

# 5. 검색 결과 출력
# 세션 상태에 저장된 검색 결과가 있는지 확인합니다.
if st.session_state.search_results is not None:
    results = st.session_state.search_results
    
    # 검색된 영상이 하나라도 있는지 확인합니다.
    if len(results) > 0:
        st.success(f"'{st.session_state.search_keyword}'에 대한 영상 {len(results)}개를 찾았습니다!")
        
        # 찾은 영상들을 반복하며 화면에 표시합니다.
        for video in results:
            # 영상 썸네일을 표시합니다.
            st.image(video['thumbnails'][0])
            
            # 영상 제목을 표시합니다.
            st.subheader(video['title'])
            
            # 영상을 바로 볼 수 있도록 링크를 제공합니다.
            video_url = "https://www.youtube.com" + video['url_suffix']
            st.markdown(f"[🔗 유튜브에서 영상 보기]({video_url})")
            st.write("---") # 영상 구분을 위한 선
            
    else:
        # 검색 결과가 없는 경우, 실패 메시지를 표시합니다.
        st.error("입력하신 단어가 포함된 영상을 찾지 못했습니다. 😢")