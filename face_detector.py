#!/usr/bin/env python
# -*- coding: utf-8 -*-

import cv2
import mediapipe as mp

# =========================================
# 🧩 Mediapipe 초기화 (Face Detection)
# =========================================
# 얼굴 검출(Detection) 대신 얼굴 랜드마크(Mesh)를 사용합니다.
mp_face_mesh = mp.solutions.face_mesh
mp_drawing = mp.solutions.drawing_utils
mp_styles = mp.solutions.drawing_styles

# FaceMesh 모델 초기화
face_mesh = mp_face_mesh.FaceMesh(
    static_image_mode=False,        # 동영상 입력
    max_num_faces=1,                # 최대 얼굴 개수 (원하는 대로 설정 가능)
    min_detection_confidence=0.5,   # 탐지 신뢰도
    min_tracking_confidence=0.5     # 추적 신뢰도
)

# =========================================
# 📸 카메라 연결
# =========================================
cap = cv2.VideoCapture(0)            # 기본 카메라 사용시
#cap = cv2.VideoCapture("face.mp4")   # 동영상 파일 사용 시 (파일이 있다면 주석 해제)

print("📷 카메라 스트림 시작 — ESC를 눌러 종료합니다.")

while cap.isOpened():
    success, image = cap.read()
    if not success:
        print("⚠️ 프레임을 읽지 못했습니다. 카메라 연결을 확인하세요.")
        # 동영상 파일일 경우, 파일 끝에 도달하면 break
        if cap.get(cv2.CAP_PROP_POS_FRAMES) == cap.get(cv2.CAP_PROP_FRAME_COUNT):
             break
        break

    # 좌우 반전 (셀카 뷰)
    image = cv2.flip(image, 1)

    # BGR → RGB 변환
    image_rgb = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)

    # 얼굴 검출 및 랜드마크 추출 수행
    # 'readonly' 성능 최적화를 위해 image를 immutable하게 설정
    image_rgb.flags.writeable = False
    result = face_mesh.process(image_rgb)
    image_rgb.flags.writeable = True


    # 🧑‍ 얼굴 랜드마크 표시
    if result.multi_face_landmarks:
        for face_landmarks in result.multi_face_landmarks:
            # 얼굴 전체의 468개 랜드마크를 선으로 연결하여 표시
            mp_drawing.draw_landmarks(
                image,
                face_landmarks,
                mp_face_mesh.FACEMESH_TESSELATION, # 얼굴 외곽, 눈, 입, 코 등 구조를 선으로 연결
                mp_drawing.DrawingSpec(color=(80, 110, 10), thickness=1, circle_radius=1), # 점 스타일
                mp_drawing.DrawingSpec(color=(80, 256, 121), thickness=1, circle_radius=1)  # 선 스타일
            )
            # 눈, 눈썹, 입술, 얼굴 윤곽 등 중요한 구조만 표시하려면
            # mp_face_mesh.FACEMESH_CONTOURS 를 사용합니다.

    # 화면 표시
    cv2.imshow('🧑‍ MediaPipe Face Mesh Detector', image)

    # ESC 키로 종료
    if cv2.waitKey(5) & 0xFF == 27:
        print("👋 종료합니다.")
        break

# =========================================
# 🔚 종료 처리
# =========================================
cap.release()
cv2.destroyAllWindows()