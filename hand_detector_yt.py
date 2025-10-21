#!/usr/bin/env python
# -*- coding: utf-8 -*-

import cv2
import mediapipe as mp
import yt_dlp

# =========================================
# ⚙️ 보조 함수: 유튜브 스트림 URL 추출
# =========================================
def get_youtube_stream_url(url):
    """
    yt-dlp를 이용해 OpenCV가 재생 가능한 mp4 스트림 URL을 추출
    """
    ydl_opts = {
        'quiet': True,              # 로그 출력 안 함
        'format': 'best[ext=mp4]/best', # mp4 형식 우선 선택
        'noplaylist': True,
    }

    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(url, download=False)
            # 스트림 URL 정보 추출
            stream_url = info.get('url', None)
            return stream_url
    except Exception as e:
        print(f"yt-dlp 오류: {e}")
        return None

# =========================================
# 🎬 메인 로직
# =========================================
# 📺 사용할 유튜브 영상 URL
youtube_url = "https://youtu.be/GuJ2K8MVJx8"

print(f"🎬 YouTube 스트림 URL을 가져오는 중...")
video_stream_url = get_youtube_stream_url(youtube_url)
if video_stream_url is None:
    print("❌ 유튜브 스트림 URL 추출 실패. 종료합니다.")
    exit()

# 🧩 Mediapipe 초기화
mp_hands = mp.solutions.hands
mp_drawing = mp.solutions.drawing_utils
mp_styles = mp.solutions.drawing_styles

hands = mp_hands.Hands(
    static_image_mode=False,       # 동영상 입력
    max_num_hands=2,              # 최대 손 개수
    min_detection_confidence=0.5, # 탐지 신뢰도
    min_tracking_confidence=0.5   # 추적 신뢰도
)

# 🎥 YouTube 영상 연결
cap = cv2.VideoCapture(video_stream_url)

if not cap.isOpened():
    print("❌ YouTube 영상을 열 수 없습니다. (URL 또는 네트워크 확인)")
    exit()

print("✅ YouTube 스트림 재생 시작 - ESC를 눌러 종료합니다.")

while cap.isOpened():
    success, image = cap.read()
    if not success:
        print("⚠️ 프레임 읽기가 끊겼거나 프레임을 읽지 못했습니다.")
        # 동영상 끝에 도달했거나 스트림 끊김으로 간주하고 종료
        break

    # 좌우 반전 (셀카 뷰)
    image = cv2.flip(image, 1)

    # BGR → RGB 변환
    image_rgb = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)

    # 손 검출 수행
    result = hands.process(image_rgb)

    # 🖐️ 손 랜드마크 표시
    if result.multi_hand_landmarks:
        for hand_landmarks in result.multi_hand_landmarks:
            mp_drawing.draw_landmarks(
                image,
                hand_landmarks,
                mp_hands.HAND_CONNECTIONS,
                mp_styles.get_default_hand_landmarks_style(),
                mp_styles.get_default_hand_connections_style()
            )

    # 결과 화면 표시
    cv2.imshow('🖐️ MediaPipe Hand Detector (YouTube)', image)

    # ESC 키로 종료
    if cv2.waitKey(5) & 0xFF == 27: # ESC 키 코드 27
        print("👋 종료합니다.")
        break

# 🔚 종료 처리
cap.release()
cv2.destroyAllWindows()