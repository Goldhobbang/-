import tkinter as tk
import time

class CounterApp:
    def __init__(self, master):
        self.master = master
        master.title("카운터 놀이")
        master.geometry("600x500")
        master.configure(bg="#87CEFA")

        self.count = 0
        self.running = False
        self.start_time = None
        self.elapsed = 0.0

        # 통합 라벨 (카운트와 스톱워치)
        self.display_label = tk.Label(
            master,
            text="카운트: 0\n00:00:00.00\n시간당 카운트: 0",
            font=("나눔스퀘어라운드", 28, "bold"),
            fg="#000000",
            bg="#87CEFA",
            bd=6,
            relief="groove",
            width=16,
            pady=20,
            justify="center"
        )
        self.display_label.pack(pady=30)

        # 아무것도 안쓰인 박스 + 카운트 글자
        self.button = tk.Button(
            master,
            text="카운트",
            command=self.increment,
            font=("나눔스퀘어라운드", 20, "bold"),
            fg="#FFFFFF",
            bg="#FFA500",
            activebackground="#32CD32",
            activeforeground="#FFFFFF",
            bd=8,
            relief="raised",
            width=12,
            height=2,
            cursor="hand2",
            highlightbackground="#32CD32",
            highlightthickness=3
        )
        self.button.pack(pady=10)

        # 버튼도 눌린 효과(press/release) 추가
        self.button.bind('<ButtonPress-1>', lambda e: self.button.config(relief="sunken"))
        self.button.bind('<ButtonRelease-1>', lambda e: self.button.config(relief="raised"))

        # 버튼 프레임
        btn_frame = tk.Frame(master, bg="#87CEFA")
        btn_frame.pack(pady=5)

        # 카운트 초기화 버튼
        self.reset_button = tk.Button(
            btn_frame,
            text="카운트 초기화",
            command=self.reset_count,
            font=("나눔스퀘어라운드", 14, "bold"),
            fg="#FFFFFF",
            bg="#32CD32",
            activebackground="#FFA500",
            activeforeground="#222831",
            bd=6,
            relief="raised",
            width=12,
            height=1,
            cursor="hand2"
        )
        self.reset_button.grid(row=0, column=0, padx=5)

        # 스톱워치 시작/정지 버튼
        self.start_stop_button = tk.Button(
            btn_frame,
            text="스톱워치 시작",
            command=self.toggle_stopwatch,
            font=("나눔스퀘어라운드", 14, "bold"),
            fg="#FFFFFF",
            bg="#FFA500",
            activebackground="#32CD32",
            activeforeground="#FFFFFF",
            bd=6,
            relief="raised",
            width=12,
            height=1,
            cursor="hand2"
        )
        self.start_stop_button.grid(row=0, column=1, padx=5)

        # 스톱워치 초기화 버튼
        self.reset_stopwatch_button = tk.Button(
            btn_frame,
            text="스톱워치 초기화",
            command=self.reset_stopwatch,
            font=("나눔스퀘어라운드", 14, "bold"),
            fg="#FFFFFF",
            bg="#32CD32",
            activebackground="#FFA500",
            activeforeground="#222831",
            bd=6,
            relief="raised",
            width=12,
            height=1,
            cursor="hand2"
        )
        self.reset_stopwatch_button.grid(row=0, column=2, padx=5)

        # 종료 버튼
        self.exit_button = tk.Button(
            master,
            text="종료",
            command=master.quit,
            font=("나눔스퀘어라운드", 14, "bold"),
            fg="#FFFFFF",
            bg="#FF6347",
            activebackground="#FFB6C1",
            activeforeground="#222831",
            bd=6,
            relief="raised",
            width=10,
            height=1,
            cursor="hand2"
        )
        self.exit_button.pack(pady=20)

        # 스페이스바 키 바인딩
        master.bind('<space>', lambda event: self.increment())

        self.update_display()

    def update_display(self):
        mins, secs = divmod(int(self.elapsed), 60)
        hours, mins = divmod(mins, 60)
        millis = int((self.elapsed - int(self.elapsed)) * 100)
        stopwatch_text = f"{hours:02d}:{mins:02d}:{secs:02d}.{millis:02d}"
        # CPM(분당 카운트) 계산, 소수점 첫째자리까지
        if self.running:
            minutes_elapsed = self.elapsed / 60 if self.elapsed > 0 else 0
        else:
            # 멈췄을 때는 마지막 전체 시간 기준
            minutes_elapsed = self.elapsed / 60 if self.elapsed > 0 else 0
        if minutes_elapsed > 0:
            count_per_minute = round(self.count / minutes_elapsed, 1)
        else:
            count_per_minute = 0.0
        self.display_label.config(
            text=f"카운트: {self.count}\n{stopwatch_text}\nEPM: {count_per_minute}"
        )

    def increment(self):
        self.count += 1
        self.update_display()

    def reset_count(self):
        self.count = 0
        self.update_display()

    def toggle_stopwatch(self):
        if not self.running:
            self.running = True
            self.start_stop_button.config(text="스톱워치 정지")
            self.start_time = time.time() - self.elapsed
            self.update_stopwatch()
        else:
            self.running = False
            self.start_stop_button.config(text="스톱워치 시작")
            self.elapsed = time.time() - self.start_time

    def update_stopwatch(self):
        if self.running:
            self.elapsed = time.time() - self.start_time
            self.update_display()
            self.master.after(10, self.update_stopwatch)

    def reset_stopwatch(self):
        self.running = False
        self.elapsed = 0.0
        self.start_time = None
        self.start_stop_button.config(text="스톱워치 시작")
        self.update_display()


if __name__ == "__main__":
    root = tk.Tk()
    app = CounterApp(root)
    root.mainloop()