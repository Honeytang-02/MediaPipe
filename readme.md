# 🖐️ Face & Hand Detection Project (MediaPipe & OpenCV)

이 프로젝트는 Google의 **MediaPipe** 라이브러리와 **OpenCV**를 활용하여 웹캠 또는 동영상 스트림에서 실시간으로 **손(Hand)**과 **얼굴(Face)의 랜드마크**를 감지하고 시각화하는 파이썬 애플리케이션 모음입니다.

## 🛠️ 요구 사항 (Prerequisites)

이 프로젝트를 실행하기 위해 다음 라이브러리들이 필요합니다. 특히, `hand_detector_youtube.py` 파일을 실행하려면 `yt-dlp`가 추가로 필요합니다.

```bash
pip install opencv-python mediapipe numpy
# YouTube 스트림을 사용하려면 다음 라이브러리가 추가로 필요합니다.
pip install yt-dlp
```

# 손 감지
python hand_detector.py

# 얼굴 감지 (Face Mesh)
python face_detector.py

# 손 & 얼굴 동시 감지
python multi_detector.py

# hand_detector_yt.py 내부 수정 필요
youtube_url = "[https://www.youtube.com/shorts/PYsxeDP7J0Q?feature=share](https://www.youtube.com/shorts/PYsxeDP7J0Q?feature=share)"

# 실행
python hand_detector_yt.py
