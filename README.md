# ✦ QUIZ MASTER

Python 기본 라이브러리(`tkinter`)만으로 만든 **데스크톱 퀴즈 게임**입니다.
문제를 풀고, 점수를 리더보드에 기록하고, 틀린 문제는 오답 노트로 복습할 수 있습니다.

![Python](https://img.shields.io/badge/Python-3.8%2B-3776AB?logo=python&logoColor=white)
![GUI](https://img.shields.io/badge/GUI-tkinter-8065F7)
![Dependencies](https://img.shields.io/badge/dependencies-none-38C995)

---

## 📌 주요 기능

| 기능 | 설명 |
| --- | --- |
| 🎮 **게임 시작** | 등록된 문제 중 최대 10문제를 무작위로 출제합니다. 선택지 순서도 매번 섞입니다. |
| ✅ **즉시 채점 & 해설** | 답을 고르면 정답 여부와 해설을 바로 보여줍니다. (정답 1개당 10점) |
| 🏆 **리더보드** | 이름을 입력해 결과를 저장하면 점수·정답률 순으로 정렬해 상위 100개까지 표시합니다. |
| 📝 **오답 노트** | 틀린 문제, 내가 고른 답, 정답, 해설을 저장합니다. 같은 문제는 중복 저장되지 않으며 개별 삭제가 가능합니다. |
| 🛠️ **문제 관리** | 프로그램 안에서 문제를 추가·삭제할 수 있고, 변경 내용은 `questions.json`에 저장됩니다. |
| 🔍 **문제 파일 검증** | `questions.json`의 형식과 정답 번호가 올바른지 실행 시 확인하고, 오류가 있으면 알려줍니다. |

---

## 🚀 시작하기

### 요구 사항

- Python 3.8 이상
- `tkinter` (Windows / macOS 공식 Python 설치본에는 기본 포함)
- 별도로 설치할 패키지는 없습니다.

> **참고**: UI 글꼴로 `맑은 고딕`을 사용합니다. Windows에서 가장 보기 좋게 표시되며,
> macOS / Linux에서는 시스템 기본 글꼴로 대체되어 모양이 조금 다를 수 있습니다.

### 설치 및 실행

```bash
# 1. 저장소 복제
git clone https://github.com/20231096/Quiz_App_Test.git
cd Quiz_App_Test/Quiz_App_Ver10

# 2. 실행
python app.py
```

> Linux에서 `tkinter`가 없다면 먼저 설치해 주세요.
> ```bash
> sudo apt install python3-tk
> ```

---

## 🗂️ 프로젝트 구조

```
Quiz_App_Test/
├── README.md
└── Quiz_App_Ver10/
    ├── app.py            # 프로그램 전체 코드 (GUI + 로직)
    ├── questions.json    # 문제 데이터
    ├── scores.json       # 리더보드 기록 (자동 생성/갱신)
    ├── wrong_notes.json  # 오답 노트 (자동 생성/갱신)
    └── .gitignore
```

모든 데이터 파일은 `app.py`가 있는 폴더를 기준으로 읽고 저장됩니다.
파일이 없으면 프로그램이 처음 실행될 때 자동으로 만들어 주며,
`questions.json`이 없을 경우 기본 샘플 문제가 생성됩니다.

---

## ✍️ 문제 추가하기

### 방법 1. 프로그램에서 추가

메인 화면 → **문제 관리**에서 문제, 선택지 4개, 정답 번호(1~4), 해설을 입력하고 **문제 추가**를 누릅니다.
등록된 문제 목록에서 **삭제** 버튼으로 문제를 지울 수도 있습니다.

### 방법 2. `questions.json` 직접 편집

```json
[
  {
    "question": "Python에서 화면에 글자를 출력할 때 사용하는 함수는?",
    "options": ["input()", "print()", "len()", "type()"],
    "answer": 1,
    "explanation": "print()는 값을 화면에 출력하는 함수입니다."
  }
]
```

| 필드 | 타입 | 설명 |
| --- | --- | --- |
| `question` | string | 문제 내용 |
| `options` | list | 선택지 (2개 이상, 화면에는 A~D로 표시되므로 **4개를 권장**) |
| `answer` | int | 정답 선택지의 번호 — **0부터 시작** (`0`이 첫 번째 선택지) |
| `explanation` | string | 정답 확인 화면과 오답 노트에 표시될 해설 (선택) |

> ⚠️ 프로그램의 문제 관리 화면에서는 정답을 **1~4**로 입력하지만,
> JSON 파일에는 **0~3** 으로 저장됩니다. 파일을 직접 수정할 때 주의해 주세요.

---

## 🎯 점수 계산

- 정답 1개당 **10점**
- 한 게임은 최대 **10문제** (등록된 문제가 10개보다 적으면 전체 출제)
- 리더보드는 **점수 → 정답률** 순으로 정렬됩니다.
- 이름은 최대 16자까지 입력할 수 있습니다.

---

## 🧰 사용 기술

- **Language**: Python 3
- **GUI**: tkinter / ttk
- **Data**: JSON 파일 기반 로컬 저장
