# Quiz Master

Python Tkinter로 만든 로컬 저장형 퀴즈 게임입니다.

## 실행
```bash
python app.py
```
Python 3가 필요하며 외부 패키지 설치는 필요하지 않습니다.

## 기능
- Tkinter 기반 GUI
- JSON 문제 파일에서 문제 불러오기
- 문제 순서 무작위 섞기
- 4지선다 문제 풀이 및 점수 계산
- 문제를 표시할 때마다 A/B/C/D 선택지 순서를 무작위로 섞고, 원래 정답을 기준으로 정확하게 채점
- 결과 화면에서 플레이어 이름 입력
- 이름, 점수, 정답률, 날짜를 `scores.json`에 로컬 저장
- 점수 및 정답률 기준 리더보드
- 오답과 해설을 `wrong_notes.json`에 저장 (문제 내용 기준 중복 방지)
- 오답 노트에서 불필요한 오답 기록 개별 삭제 (원본 문제와 점수 기록은 유지)
- GUI에서 새 문제 추가

## JSON 문제 형식
`answer`는 선택지의 인덱스이며 0부터 시작합니다.
예를 들어 두 번째 선택지가 정답이면 `"answer": 1`입니다.

```json
{
  "question": "문제 내용",
  "options": ["선택지 1", "선택지 2", "선택지 3", "선택지 4"],
  "answer": 1,
  "explanation": "정답 해설"
}
```

## GitHub 업로드
`.gitignore`가 포함되어 있어 Python 캐시 파일 등이 제외됩니다.
개인 점수 기록을 공개 저장소에 올리지 않으려면 `scores.json`과 `wrong_notes.json`도 `.gitignore`에 추가하세요.
