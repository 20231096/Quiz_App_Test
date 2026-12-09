import json
import random
from datetime import datetime
from pathlib import Path
import tkinter as tk
from tkinter import messagebox, ttk

# 모든 데이터 파일은 app.py가 있는 폴더를 기준으로 찾습니다.
BASE_DIR = Path(__file__).resolve().parent
QUESTIONS_FILE = BASE_DIR / "questions.json"
SCORES_FILE = BASE_DIR / "scores.json"
WRONG_FILE = BASE_DIR / "wrong_notes.json"

BG = "#101522"
PANEL = "#1B2538"
PANEL_ALT = "#263650"
ACCENT = "#8065F7"
TEXT = "#F4F6FB"
MUTED = "#AAB4C8"
GREEN = "#38C995"
RED = "#FF6878"
GOLD = "#FFC857"

SAMPLE_QUESTIONS = [
    {
        "question": "Python에서 화면에 글자를 출력할 때 사용하는 함수는?",
        "options": ["input()", "print()", "len()", "type()"],
        "answer": 1,
        "explanation": "print()는 값을 화면에 출력하는 함수입니다."
    },
    {
        "question": "리스트를 만드는 기호는 무엇일까요?",
        "options": ["{}", "()", "[]", "<>"],
        "answer": 2,
        "explanation": "파이썬 리스트는 대괄호 []로 만듭니다."
    },
    {
        "question": "다음 중 문자열 자료형은?",
        "options": ["25", "3.14", "'hello'", "True"],
        "answer": 2,
        "explanation": "따옴표로 감싼 값은 문자열(str)입니다."
    },
    {
        "question": "조건에 따라 코드를 실행할 때 사용하는 키워드는?",
        "options": ["for", "if", "def", "import"],
        "answer": 1,
        "explanation": "if는 조건문을 작성할 때 사용합니다."
    },
    {
        "question": "함수를 정의할 때 사용하는 키워드는?",
        "options": ["func", "function", "def", "make"],
        "answer": 2,
        "explanation": "파이썬에서는 def 키워드로 함수를 정의합니다."
    },
    {
        "question": "CPU는 무엇의 약자일까요?",
        "options": ["Central Process Unit", "Core Processing Unit",
                    "Central Processing Unit", "Computer Personal Unit"],
        "answer": 2,
        "explanation": "CPU는 Central Processing Unit의 약자입니다."
    }
]


def save_json(path, data):
    with path.open("w", encoding="utf-8") as file:
        json.dump(data, file, ensure_ascii=False, indent=2)


def load_json(path, default):
    try:
        with path.open("r", encoding="utf-8") as file:
            return json.load(file)
    except (FileNotFoundError, json.JSONDecodeError):
        return default


def validate_questions(data):
    """문제 JSON의 필수 항목과 정답 인덱스를 확인합니다."""
    if not isinstance(data, list):
        raise ValueError("문제 파일의 최상위 구조는 리스트여야 합니다.")
    for number, question in enumerate(data, 1):
        if not isinstance(question, dict):
            raise ValueError(f"{number}번 문제 형식이 올바르지 않습니다.")
        options = question.get("options")
        answer = question.get("answer")
        if not question.get("question") or not isinstance(options, list) or len(options) < 2:
            raise ValueError(f"{number}번 문제의 질문 또는 선택지가 올바르지 않습니다.")
        if not isinstance(answer, int) or isinstance(answer, bool) or not 0 <= answer < len(options):
            raise ValueError(f"{number}번 문제의 answer는 선택지의 0부터 시작하는 번호여야 합니다.")
    return data


class QuizMaster:
    def __init__(self, root):
        self.root = root
        self.root.title("QUIZ MASTER")
        self.root.geometry("1200x820")
        self.root.minsize(1000, 720)
        self.root.configure(bg=BG)

        if not QUESTIONS_FILE.exists():
            save_json(QUESTIONS_FILE, SAMPLE_QUESTIONS)
        if not SCORES_FILE.exists():
            save_json(SCORES_FILE, [])
        if not WRONG_FILE.exists():
            save_json(WRONG_FILE, [])

        self.questions = self.read_questions()
        self.scores = load_json(SCORES_FILE, [])
        self.show_home()

    def read_questions(self):
        try:
            return validate_questions(load_json(QUESTIONS_FILE, SAMPLE_QUESTIONS))
        except ValueError as error:
            messagebox.showerror("문제 파일 오류", str(error))
            return []

    def clear(self):
        for widget in self.root.winfo_children():
            widget.destroy()

    def button(self, parent, text, command, color=ACCENT, width=None):
        return tk.Button(
            parent, text=text, command=command, bg=color, fg=TEXT,
            activebackground="#9B87FF", activeforeground=TEXT,
            relief="flat", bd=0, font=("맑은 고딕", 15, "bold"),
            cursor="hand2", padx=26, pady=17, width=width
        )

    def heading(self, title, subtitle=""):
        tk.Label(self.root, text=title, bg=BG, fg=TEXT,
                 font=("맑은 고딕", 33, "bold")).pack(pady=(25, 5))
        if subtitle:
            tk.Label(self.root, text=subtitle, bg=BG, fg=MUTED,
                     font=("맑은 고딕", 14)).pack(pady=(0, 24))

    def show_home(self):
        self.clear()
        wrap = tk.Frame(self.root, bg=BG)
        wrap.pack(expand=True, fill="both")
        tk.Label(wrap, text="✦ QUIZ MASTER ✦", bg=BG, fg=ACCENT,
                 font=("맑은 고딕", 46, "bold")).pack(pady=(85, 12))
        tk.Label(wrap, text="지식을 플레이하고, 점수로 기록하자!", bg=BG, fg=MUTED,
                 font=("맑은 고딕", 16)).pack(pady=(0, 38))
        card = tk.Frame(wrap, bg=PANEL, padx=78, pady=46)
        card.pack()
        self.button(card, "게임 시작", self.start_quiz, width=28).pack(pady=9)
        self.button(card, "리더보드", self.show_leaderboard, PANEL_ALT, width=28).pack(pady=9)
        self.button(card, "문제 관리", self.show_question_manager, PANEL_ALT, width=28).pack(pady=9)
        self.button(card, "오답 노트", self.show_wrong_notes, PANEL_ALT, width=28).pack(pady=9)
        tk.Label(wrap, text=f"등록된 문제 {len(self.questions)}개  ·  기록 {len(self.scores)}개",
                 bg=BG, fg=MUTED, font=("맑은 고딕", 12)).pack(pady=26)

    def start_quiz(self):
        self.questions = self.read_questions()
        if not self.questions:
            messagebox.showwarning("문제 없음", "문제 관리에서 문제를 추가해 주세요.")
            return
        # 참고한 GitHub 예제의 핵심: 문제 순서를 무작위로 섞습니다.
        shuffled = self.questions.copy()
        random.shuffle(shuffled)
        self.current_questions = shuffled[:min(10, len(shuffled))]
        self.index = 0
        self.score = 0
        self.wrong_answers = []
        self.show_question()

    def show_question(self):
        self.clear()
        question = self.current_questions[self.index]
        outer = tk.Frame(self.root, bg=BG, padx=55)
        outer.pack(fill="both", expand=True)

        top = tk.Frame(outer, bg=BG)
        top.pack(fill="x", pady=(28, 18))
        tk.Label(top, text=f"QUESTION {self.index + 1:02d} / {len(self.current_questions):02d}",
                 bg=BG, fg=ACCENT, font=("맑은 고딕", 14, "bold")).pack(side="left")
        tk.Label(top, text=f"SCORE  {self.score}", bg=BG, fg=GOLD,
                 font=("맑은 고딕", 14, "bold")).pack(side="right")

        track = tk.Frame(outer, bg=PANEL_ALT, height=8)
        track.pack(fill="x", pady=(0, 28))
        track.pack_propagate(False)
        tk.Frame(track, bg=ACCENT,
                 width=max(1, int(800 * (self.index + 1) / len(self.current_questions))
                 )).pack(side="left", fill="y")

        panel = tk.Frame(outer, bg=PANEL, padx=35, pady=30)
        panel.pack(fill="both", expand=True)
        tk.Label(panel, text=question["question"], bg=PANEL, fg=TEXT,
                 font=("맑은 고딕", 23, "bold"), wraplength=950,
                 justify="center").pack(pady=(12, 25))

        # 선택지의 원래 인덱스를 함께 보관한 뒤 섞습니다.
        # 화면에 보이는 A/B/C/D 순서와 무관하게 원래 정답 인덱스로 채점합니다.
        shuffled_options = list(enumerate(question["options"]))
        random.shuffle(shuffled_options)
        for display_index, (original_index, option) in enumerate(shuffled_options):
            self.button(
                panel, f"{'ABCD'[display_index]}.  {option}",
                lambda selected=original_index: self.answer_question(selected),
                PANEL_ALT
            ).pack(fill="x", pady=6)

        tk.Label(outer, text="선택지를 누르면 정답 확인 후 다음 문제로 이동합니다.",
                 bg=BG, fg=MUTED, font=("맑은 고딕", 10)).pack(pady=13)

    def answer_question(self, selected_index):
        question = self.current_questions[self.index]
        correct_index = question["answer"]
        is_correct = selected_index == correct_index

        if is_correct:
            self.score += 10
        else:
            self.wrong_answers.append({
                "question": question["question"],
                "your_answer": question["options"][selected_index],
                "correct_answer": question["options"][correct_index],
                "explanation": question.get("explanation", "")
            })

        self.clear()
        panel = tk.Frame(self.root, bg=PANEL, padx=45, pady=40)
        panel.pack(expand=True, fill="both", padx=70, pady=70)
        tk.Label(panel, text="정답입니다!" if is_correct else "아쉽지만 오답입니다.",
                 bg=PANEL, fg=GREEN if is_correct else RED,
                 font=("맑은 고딕", 25, "bold")).pack(pady=15)
        tk.Label(panel, text=f"정답: {question['options'][correct_index]}",
                 bg=PANEL, fg=TEXT, font=("맑은 고딕", 15, "bold")).pack(pady=8)
        tk.Label(panel, text=question.get("explanation", ""),
                 bg=PANEL, fg=MUTED, font=("맑은 고딕", 11),
                 wraplength=650).pack(pady=8)
        self.button(panel, "다음 문제", self.next_question).pack(pady=25)

    def next_question(self):
        self.index += 1
        if self.index >= len(self.current_questions):
            self.show_result()
        else:
            self.show_question()

    def show_result(self):
        total = len(self.current_questions)
        correct = total - len(self.wrong_answers)
        accuracy = round(correct / total * 100) if total else 0
        self.last_result = {
            "score": self.score, "total": total, "correct": correct,
            "wrong": len(self.wrong_answers), "accuracy": accuracy
        }
        self.clear()
        panel = tk.Frame(self.root, bg=PANEL, padx=50, pady=35)
        panel.pack(expand=True, fill="both", padx=65, pady=45)
        tk.Label(panel, text="QUIZ COMPLETE!", bg=PANEL, fg=ACCENT,
                 font=("맑은 고딕", 33, "bold")).pack(pady=(5, 12))
        tk.Label(panel, text=f"{self.score} 점", bg=PANEL, fg=GOLD,
                 font=("맑은 고딕", 42, "bold")).pack(pady=5)
        tk.Label(panel, text=f"정답 {correct}개  ·  오답 {len(self.wrong_answers)}개  ·  정답률 {accuracy}%",
                 bg=PANEL, fg=TEXT, font=("맑은 고딕", 14)).pack(pady=10)
        tk.Label(panel, text="리더보드에 기록할 이름을 입력하세요.",
                 bg=PANEL, fg=MUTED, font=("맑은 고딕", 11)).pack(pady=(12, 15))
        self.name_var = tk.StringVar()
        entry = tk.Entry(panel, textvariable=self.name_var, font=("맑은 고딕", 14),
                         justify="center", bg="#F4F6FB", fg="#111827", relief="flat")
        entry.pack(ipady=9, ipadx=8)
        entry.focus_set()
        self.button(panel, "결과 저장 및 리더보드 등록", self.save_result).pack(pady=17)
        self.button(panel, "메인 화면", self.show_home, PANEL_ALT).pack()

    def save_result(self):
        name = self.name_var.get().strip()
        if not name:
            messagebox.showwarning("이름 입력", "이름을 입력해 주세요.")
            return
        if len(name) > 16:
            messagebox.showwarning("이름 길이", "이름은 16자 이하로 입력해 주세요.")
            return

        result = dict(self.last_result)
        result.update({"name": name, "date": datetime.now().strftime("%Y-%m-%d %H:%M")})

        scores = load_json(SCORES_FILE, [])
        scores.append(result)
        scores.sort(key=lambda item: (item.get("score", 0), item.get("accuracy", 0)), reverse=True)
        save_json(SCORES_FILE, scores)

        notes = load_json(WRONG_FILE, [])
        # 문제 문장 기준으로 중복을 제거합니다. 기존 오답 기록도 함께 정리합니다.
        unique_notes = {}
        for note in notes:
            key = " ".join(note.get("question", "").split()).casefold()
            if key:
                unique_notes[key] = note

        # 이미 오답 노트에 있는 문제는 다시 추가하지 않습니다.
        for item in self.wrong_answers:
            key = " ".join(item.get("question", "").split()).casefold()
            if key and key not in unique_notes:
                unique_notes[key] = {"name": name, "date": result["date"], **item}

        save_json(WRONG_FILE, list(unique_notes.values()))

        messagebox.showinfo("저장 완료", f"{name}님의 기록이 로컬 파일에 저장되었습니다.")
        self.show_leaderboard()

    def show_leaderboard(self):
        scores = load_json(SCORES_FILE, [])
        scores.sort(
            key=lambda item: (item.get("score", 0), item.get("accuracy", 0)),
            reverse=True
        )
        self.clear()
        self.heading("🏆 LEADERBOARD", "점수와 정답률을 기준으로 정렬됩니다.")

        panel = tk.Frame(self.root, bg=PANEL, padx=22, pady=20)
        panel.pack(fill="both", expand=True, padx=45, pady=(0, 15))

        # 글자 수가 아닌 실제 표의 열 너비를 기준으로 정렬합니다.
        style = ttk.Style(self.root)
        style.theme_use("clam")
        style.configure(
            "Leaderboard.Treeview",
            background=PANEL_ALT,
            foreground=TEXT,
            fieldbackground=PANEL_ALT,
            rowheight=54,
            font=("맑은 고딕", 12),
            borderwidth=0
        )
        style.configure(
            "Leaderboard.Treeview.Heading",
            background=PANEL,
            foreground=ACCENT,
            font=("맑은 고딕", 12, "bold"),
            relief="flat",
            padding=(10, 16)
        )
        style.map(
            "Leaderboard.Treeview",
            background=[("selected", ACCENT)],
            foreground=[("selected", TEXT)]
        )

        columns = ("rank", "name", "score", "accuracy", "date")
        table = ttk.Treeview(
            panel,
            columns=columns,
            show="headings",
            style="Leaderboard.Treeview",
            height=min(max(len(scores), 5), 15)
        )
        headings = {
            "rank": ("순위", 75),
            "name": ("이름", 150),
            "score": ("점수", 110),
            "accuracy": ("정답률", 120),
            "date": ("날짜", 250),
        }
        for column, (label, width) in headings.items():
            table.heading(column, text=label, anchor="center")
            table.column(column, width=width, minwidth=65, anchor="center", stretch=True)

        scrollbar = ttk.Scrollbar(panel, orient="vertical", command=table.yview)
        table.configure(yscrollcommand=scrollbar.set)
        table.pack(side="left", fill="both", expand=True)
        if scores:
            scrollbar.pack(side="right", fill="y")
            for rank, item in enumerate(scores[:100], 1):
                values = (
                    rank,
                    item.get("name", "익명"),
                    item.get("score", 0),
                    f"{item.get('accuracy', 0)}%",
                    item.get("date", "")
                )
                table.insert("", "end", values=values)
        else:
            tk.Label(
                panel,
                text="아직 저장된 기록이 없습니다.",
                bg=PANEL,
                fg=MUTED,
                font=("맑은 고딕", 12)
            ).pack(pady=30)

        self.button(self.root, "메인 화면", self.show_home, PANEL_ALT).pack(pady=10)

    def show_wrong_notes(self):
        notes = load_json(WRONG_FILE, [])

        # 예전 버전에서 저장된 중복 기록도 화면에 표시하기 전에 정리합니다.
        unique_notes = {}
        for item in notes:
            key = " ".join(item.get("question", "").split()).casefold()
            if key:
                unique_notes[key] = item
        notes = list(unique_notes.values())
        if notes != load_json(WRONG_FILE, []):
            save_json(WRONG_FILE, notes)

        self.clear()
        self.heading("오답 노트", "틀린 문제와 정답, 해설을 다시 확인하세요.")

        area = tk.Frame(self.root, bg=PANEL)
        area.pack(fill="both", expand=True, padx=45, pady=10)

        canvas = tk.Canvas(area, bg=PANEL, highlightthickness=0)
        scrollbar = tk.Scrollbar(area, orient="vertical", command=canvas.yview)
        inner = tk.Frame(canvas, bg=PANEL)
        window_id = canvas.create_window((0, 0), window=inner, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)

        inner.bind(
            "<Configure>",
            lambda event: canvas.configure(scrollregion=canvas.bbox("all"))
        )
        canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

        note_cards = []

        if not notes:
            tk.Label(
                inner, text="아직 오답 기록이 없습니다.",
                bg=PANEL, fg=MUTED, font=("맑은 고딕", 12)
            ).pack(pady=30)

        # 최신 오답이 먼저 보이도록 역순으로 표시합니다.
        for note_index, item in enumerate(reversed(notes)):
            original_index = len(notes) - 1 - note_index

            card = tk.Frame(inner, bg=PANEL_ALT, padx=14, pady=12)
            content = tk.Frame(card, bg=PANEL_ALT)
            content.pack(side="left", fill="both", expand=True, padx=(0, 8))

            question_label = tk.Label(
                content, text=item.get("question", ""),
                bg=PANEL_ALT, fg=TEXT, justify="left", anchor="w",
                font=("맑은 고딕", 11, "bold"), wraplength=360
            )
            question_label.pack(anchor="w", fill="x")

            answer_label = tk.Label(
                content,
                text=f"내 답: {item.get('your_answer', '')}  /  정답: {item.get('correct_answer', '')}",
                bg=PANEL_ALT, fg=GOLD, justify="left", anchor="w",
                font=("맑은 고딕", 10), wraplength=360
            )
            answer_label.pack(anchor="w", fill="x", pady=4)

            explanation_label = tk.Label(
                content, text=item.get("explanation", ""),
                bg=PANEL_ALT, fg=MUTED, justify="left", anchor="w",
                font=("맑은 고딕", 9), wraplength=360
            )
            explanation_label.pack(anchor="w", fill="x")

            def delete_note(index=original_index):
                current_notes = load_json(WRONG_FILE, [])
                if not 0 <= index < len(current_notes):
                    self.show_wrong_notes()
                    return

                question_text = current_notes[index].get("question", "이 문제")
                if not messagebox.askyesno(
                    "오답 삭제 확인",
                    f"이 오답 기록을 삭제할까요?\\n\\n{question_text}\\n\\n원본 문제와 점수 기록은 삭제되지 않습니다."
                ):
                    return

                del current_notes[index]
                save_json(WRONG_FILE, current_notes)
                self.show_wrong_notes()

            self.button(card, "삭제", delete_note, RED).pack(side="right", padx=(8, 0))
            note_cards.append((card, question_label, answer_label, explanation_label))

        def arrange_note_cards(event=None):
            # 문제 관리 화면처럼 창 너비에 따라 열 수를 조절하고 가운데 배치합니다.
            canvas_width = max(1, canvas.winfo_width())
            canvas.itemconfigure(window_id, width=canvas_width)

            min_card_width = 420
            columns = max(1, canvas_width // min_card_width)

            for column in range(columns):
                inner.grid_columnconfigure(column, weight=1, uniform="wrong_note_cards")

            card_width = max(220, canvas_width // columns - 30)
            text_width = max(150, card_width - 105)

            for index, (card, question_label, answer_label, explanation_label) in enumerate(note_cards):
                row_index, column_index = divmod(index, columns)
                card.grid(
                    row=row_index, column=column_index,
                    sticky="nsew", padx=7, pady=5
                )
                question_label.configure(wraplength=text_width)
                answer_label.configure(wraplength=text_width)
                explanation_label.configure(wraplength=text_width)

        canvas.bind("<Configure>", arrange_note_cards)

        self.button(self.root, "메인 화면", self.show_home, PANEL_ALT).pack(pady=10)

    def show_question_manager(self):
        self.clear()
        self.heading("문제 관리", "문제를 추가하면 questions.json에 저장됩니다.")
        form = tk.Frame(self.root, bg=PANEL, padx=24, pady=18)
        form.pack(fill="x", padx=45, pady=5)

        tk.Label(form, text="문제", bg=PANEL, fg=TEXT).grid(row=0, column=0, sticky="w", pady=5)
        q_entry = tk.Entry(form, font=("맑은 고딕", 11))
        q_entry.grid(row=0, column=1, sticky="ew", pady=5)
        option_entries = []
        for i in range(4):
            tk.Label(form, text=f"선택지 {i+1}", bg=PANEL, fg=TEXT).grid(row=i+1, column=0, sticky="w", pady=4)
            entry = tk.Entry(form, font=("맑은 고딕", 11))
            entry.grid(row=i+1, column=1, sticky="ew", pady=4)
            option_entries.append(entry)

        tk.Label(form, text="정답 번호 (1~4)", bg=PANEL, fg=TEXT).grid(row=5, column=0, sticky="w", pady=5)
        answer_entry = tk.Entry(form, font=("맑은 고딕", 11))
        answer_entry.grid(row=5, column=1, sticky="ew", pady=5)
        tk.Label(form, text="해설", bg=PANEL, fg=TEXT).grid(row=6, column=0, sticky="w", pady=5)
        explanation_entry = tk.Entry(form, font=("맑은 고딕", 11))
        explanation_entry.grid(row=6, column=1, sticky="ew", pady=5)
        form.grid_columnconfigure(1, weight=1)

        def add_question():
            question_text = q_entry.get().strip()
            options = [entry.get().strip() for entry in option_entries]
            answer_text = answer_entry.get().strip()
            if not question_text or any(not option for option in options):
                messagebox.showwarning("입력 확인", "문제와 선택지 4개를 모두 입력해 주세요.")
                return
            if answer_text not in ("1", "2", "3", "4"):
                messagebox.showwarning("정답 확인", "정답 번호는 1~4 중 하나여야 합니다.")
                return
            data = self.read_questions()
            data.append({
                "question": question_text,
                "options": options,
                "answer": int(answer_text) - 1,
                "explanation": explanation_entry.get().strip()
            })
            save_json(QUESTIONS_FILE, data)
            self.questions = data
            messagebox.showinfo("추가 완료", "문제가 저장되었습니다.")
            self.show_question_manager()

        self.button(self.root, "문제 추가", add_question).pack(pady=10)

        # 등록된 문제 목록과 개별 삭제 기능
        tk.Label(self.root, text=f"등록된 문제 목록 ({len(self.questions)}개)",
                 bg=BG, fg=TEXT, font=("맑은 고딕", 13, "bold")).pack(pady=(8, 4))

        list_area = tk.Frame(self.root, bg=PANEL)
        list_area.pack(fill="both", expand=True, padx=45, pady=4)

        list_canvas = tk.Canvas(list_area, bg=PANEL, highlightthickness=0, height=170)
        list_scrollbar = tk.Scrollbar(list_area, orient="vertical", command=list_canvas.yview)
        list_inner = tk.Frame(list_canvas, bg=PANEL)
        window_id = list_canvas.create_window((0, 0), window=list_inner, anchor="nw")
        list_canvas.configure(yscrollcommand=list_scrollbar.set)
        list_canvas.pack(side="left", fill="both", expand=True)
        list_scrollbar.pack(side="right", fill="y")

        list_inner.bind(
            "<Configure>",
            lambda event: list_canvas.configure(scrollregion=list_canvas.bbox("all"))
        )

        question_cards = []

        if not self.questions:
            tk.Label(list_inner, text="등록된 문제가 없습니다.", bg=PANEL, fg=MUTED,
                     font=("맑은 고딕", 10)).pack(pady=15)

        for question_index, item in enumerate(self.questions):
            card = tk.Frame(list_inner, bg=PANEL_ALT, padx=10, pady=9)
            question_label = tk.Label(
                card, text=f"{question_index + 1}. {item['question']}",
                bg=PANEL_ALT, fg=TEXT, font=("맑은 고딕", 10, "bold"),
                anchor="w", justify="left"
            )
            question_label.pack(side="left", fill="x", expand=True, padx=(0, 8))

            def delete_question(index=question_index):
                current = self.read_questions()
                if not 0 <= index < len(current):
                    messagebox.showwarning("삭제할 수 없음", "문제 목록이 변경되었습니다. 목록을 다시 확인해 주세요.")
                    self.show_question_manager()
                    return
                target = current[index]
                confirmed = messagebox.askyesno(
                    "문제 삭제 확인",
                    f"다음 문제를 삭제할까요?\\n\\n{target['question']}\\n\\n삭제한 문제는 questions.json에서도 제거됩니다."
                )
                if not confirmed:
                    return
                del current[index]
                save_json(QUESTIONS_FILE, current)
                self.questions = current
                messagebox.showinfo("삭제 완료", "선택한 문제가 삭제되었습니다.")
                self.show_question_manager()

            self.button(card, "삭제", delete_question, RED).pack(side="right")
            question_cards.append((card, question_label))

        def arrange_question_cards(event=None):
            # 창 너비에 맞춰 카드 열 수를 바꾸고 가운데부터 균등하게 배치합니다.
            canvas_width = max(1, list_canvas.winfo_width())
            list_canvas.itemconfigure(window_id, width=canvas_width)
            min_card_width = 420
            columns = max(1, canvas_width // min_card_width)

            for column in range(columns):
                list_inner.grid_columnconfigure(column, weight=1, uniform="question_cards")

            for index, (card, question_label) in enumerate(question_cards):
                row_index, column_index = divmod(index, columns)
                card.grid(
                    row=row_index, column=column_index,
                    sticky="ew", padx=7, pady=4
                )
                question_label.configure(wraplength=max(180, canvas_width // columns - 105))

        list_canvas.bind("<Configure>", arrange_question_cards)

        self.button(self.root, "메인 화면", self.show_home, PANEL_ALT).pack(pady=8)


if __name__ == "__main__":
    root = tk.Tk()
    QuizMaster(root)
    root.mainloop()
