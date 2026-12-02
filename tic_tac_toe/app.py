import random
import tkinter as tk
from typing import Optional

from tic_tac_toe.game import Game, easy_move, medium_move, minimax_move


class TicTacToeApp:
    BG = "#f3f3f3"
    PANEL = "#ffffff"
    TEXT = "#202020"
    MUTED = "#5d5d5d"
    ACCENT = "#0078d4"
    WIN_COLOR = "#c8f7d2"
    GRID_COLOR = "#d9e2ea"

    def __init__(self, root: tk.Tk, schedule_ai: bool = True):
        self.root = root
        self.schedule_ai = schedule_ai
        self.game = Game()
        self.scores = {"X": 0, "O": 0, "draws": 0}
        self.selected_index = 4
        self._ai_after_id: Optional[str] = None

        self.mode_var = tk.StringVar(value="AI 대전")
        self.ai_difficulty_var = tk.StringVar(value="쉬움")
        self.first_player_var = tk.StringVar(value="X")
        self.status_var = tk.StringVar()
        self.score_var = tk.StringVar()
        self.cells: list[tk.Button] = []
        self._building_ui = True

        self._build_ui()
        self._bind_keys()
        self._building_ui = False
        self._on_mode_change()

    def _build_ui(self):
        self.root.title("삼목")
        self.root.geometry("480x670")
        self.root.minsize(390, 560)
        self.root.configure(bg=self.BG)
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(2, weight=1)

        header = tk.Frame(self.root, bg=self.BG)
        header.grid(row=0, column=0, sticky="ew", padx=22, pady=(18, 6))
        header.columnconfigure(0, weight=1)
        tk.Label(header, text="삼목", bg=self.BG, fg=self.TEXT,
                 font=("Segoe UI", 22, "bold")).grid(row=0, column=0, sticky="w")
        self._make_button(header, "새 게임 (R)", self.new_game, accent=True).grid(row=0, column=1, sticky="e")

        controls = tk.Frame(self.root, bg=self.BG)
        controls.grid(row=1, column=0, sticky="ew", padx=22, pady=8)
        controls.columnconfigure(1, weight=1)
        self._label(controls, "게임 모드").grid(row=0, column=0, sticky="w", padx=(0, 8), pady=3)
        self.mode_var.set("AI 대전")
        self.mode_menu = tk.OptionMenu(controls, self.mode_var, "2인 대전", "AI 대전", command=self._on_mode_change)
        self._style_option(self.mode_menu)
        self.mode_menu.grid(row=0, column=1, sticky="ew", pady=3)
        self._label(controls, "AI 난이도").grid(row=1, column=0, sticky="w", padx=(0, 8), pady=3)
        self.difficulty_menu = tk.OptionMenu(controls, self.ai_difficulty_var, "쉬움", "보통", "어려움", command=self._on_difficulty_change)
        self._style_option(self.difficulty_menu)
        self.difficulty_menu.grid(row=1, column=1, sticky="ew", pady=3)
        self._label(controls, "선공").grid(row=2, column=0, sticky="w", padx=(0, 8), pady=3)
        self.first_menu = tk.OptionMenu(controls, self.first_player_var, "X", "O", command=self._on_first_player_change)
        self._style_option(self.first_menu)
        self.first_menu.grid(row=2, column=1, sticky="ew", pady=3)

        board_frame = tk.Frame(self.root, bg=self.GRID_COLOR, highlightbackground=self.GRID_COLOR, highlightthickness=1)
        board_frame.grid(row=2, column=0, sticky="nsew", padx=22, pady=12)
        for column in range(3):
            board_frame.columnconfigure(column, weight=1, uniform="board")
        for row in range(3):
            board_frame.rowconfigure(row, weight=1, uniform="board")
        for index in range(9):
            cell = tk.Button(board_frame, text="", command=lambda i=index: self.play_cell(i),
                             bg=self.PANEL, fg=self.TEXT, activebackground="#e8f3fc", activeforeground=self.TEXT,
                             relief="flat", bd=0, font=("Segoe UI", 42, "bold"), cursor="hand2",
                             takefocus=True, highlightthickness=1, highlightbackground=self.GRID_COLOR,
                             highlightcolor=self.ACCENT)
            cell.grid(row=index // 3, column=index % 3, sticky="nsew", padx=1, pady=1)
            self.cells.append(cell)

        footer = tk.Frame(self.root, bg=self.BG)
        footer.grid(row=3, column=0, sticky="ew", padx=22, pady=(0, 18))
        footer.columnconfigure(0, weight=1)
        tk.Label(footer, textvariable=self.status_var, bg=self.BG, fg=self.TEXT,
                 font=("Segoe UI", 16, "bold")).grid(row=0, column=0, sticky="w")
        tk.Label(footer, textvariable=self.score_var, bg=self.BG, fg=self.MUTED,
                 font=("Segoe UI", 11)).grid(row=1, column=0, sticky="w", pady=(3, 10))
        actions = tk.Frame(footer, bg=self.BG)
        actions.grid(row=2, column=0, sticky="ew")
        self._make_button(actions, "전적 초기화", self.reset_scores).pack(side="left")
        tk.Label(actions, text="숫자패드 1–9 또는 방향키 + Enter · R = 새 게임",
                 bg=self.BG, fg=self.MUTED, font=("Segoe UI", 9)).pack(side="right")

    def _label(self, parent, text):
        return tk.Label(parent, text=text, bg=self.BG, fg=self.MUTED, font=("Segoe UI", 10))

    def _make_button(self, parent, text, command, accent=False):
        return tk.Button(parent, text=text, command=command, relief="flat", bd=0,
                         bg=self.ACCENT if accent else "#e5e5e5",
                         fg="#ffffff" if accent else self.TEXT,
                         activebackground="#106ebe" if accent else "#d5d5d5",
                         activeforeground="#ffffff" if accent else self.TEXT,
                         font=("Segoe UI", 10, "bold" if accent else "normal"),
                         padx=12, pady=7, cursor="hand2")

    def _style_option(self, widget):
        widget.configure(bg=self.PANEL, fg=self.TEXT, activebackground=self.PANEL,
                         activeforeground=self.TEXT, relief="flat", bd=0,
                         highlightthickness=1, highlightbackground=self.GRID_COLOR,
                         font=("Segoe UI", 10))
        widget["menu"].configure(bg=self.PANEL, fg=self.TEXT, activebackground="#e8f3fc")

    def _bind_keys(self):
        for key in "123456789":
            self.root.bind(key, lambda _event, value=key: self.play_cell(int(value) - 1))
        for key in ("<KP_1>", "<KP_2>", "<KP_3>", "<KP_4>", "<KP_5>", "<KP_6>", "<KP_7>", "<KP_8>", "<KP_9>"):
            self.root.bind(key, lambda _event: self.play_cell(int(_event.keysym[-1]) - 1))
        self.root.bind("<Key-Left>", lambda _event: self.on_arrow("Left"))
        self.root.bind("<Key-Right>", lambda _event: self.on_arrow("Right"))
        self.root.bind("<Key-Up>", lambda _event: self.on_arrow("Up"))
        self.root.bind("<Key-Down>", lambda _event: self.on_arrow("Down"))
        self.root.bind("<Return>", lambda _event: self.on_enter())
        self.root.bind("<KP_Enter>", lambda _event: self.on_enter())
        self.root.bind("r", lambda _event: self.new_game())
        self.root.bind("R", lambda _event: self.new_game())

    def _on_mode_change(self, _value=None):
        self.difficulty_menu.configure(state="normal" if self.mode_var.get() == "AI 대전" else "disabled")
        if not self._building_ui:
            self._reset_board()

    def _on_first_player_change(self, _value=None):
        if not self._building_ui:
            self._reset_board()

    def _on_difficulty_change(self, _value=None):
        if not self._building_ui:
            self._reset_board()

    def _reset_board(self):
        if self._ai_after_id:
            self.root.after_cancel(self._ai_after_id)
            self._ai_after_id = None
        self.game.reset(self.first_player_var.get())
        self.selected_index = 4
        self._render()
        self._schedule_ai_if_needed()

    def new_game(self):
        self._reset_board()

    def reset_scores(self):
        self.scores = {"X": 0, "O": 0, "draws": 0}
        self._render()

    def play_cell(self, index: int) -> bool:
        if self.mode_var.get() == "AI 대전" and self.game.current_player != self.first_player_var.get():
            return False
        moved = self.game.make_move(index)
        if not moved:
            return False
        self._record_result_if_over()
        self._render()
        self._schedule_ai_if_needed()
        return True

    def play_ai_turn(self):
        self._ai_after_id = None
        if self.game.is_over or self.mode_var.get() != "AI 대전":
            return
        if self.game.current_player == self.first_player_var.get():
            return
        if self.ai_difficulty_var.get() == "어려움":
            move = minimax_move(self.game.board, self.game.current_player)
        elif self.ai_difficulty_var.get() == "보통":
            move = medium_move(self.game.board, self.game.current_player, random)
        else:
            move = easy_move(self.game.board)
        if move is not None and self.game.make_move(move):
            self._record_result_if_over()
            self._render()
            self._schedule_ai_if_needed()

    def _schedule_ai_if_needed(self):
        if (self.schedule_ai and not self.game.is_over and self.mode_var.get() == "AI 대전"
                and self.game.current_player != self.first_player_var.get()):
            self._ai_after_id = self.root.after(220, self.play_ai_turn)

    def _record_result_if_over(self):
        if self.game.winner:
            self.scores[self.game.winner] += 1
        elif self.game.is_draw:
            self.scores["draws"] += 1

    def _render(self):
        for index, cell in enumerate(self.cells):
            mark = self.game.board[index]
            cell.configure(text=mark or "", fg=self.ACCENT if mark == "X" else "#ca5010" if mark == "O" else self.TEXT,
                           bg=self.WIN_COLOR if self.game.winning_line and index in self.game.winning_line else self.PANEL,
                           state="disabled" if self.game.is_over or mark else "normal")
        if self.game.winner:
            self.status_var.set(f"{self.game.winner} 승리!")
        elif self.game.is_draw:
            self.status_var.set("무승부!")
        elif self.mode_var.get() == "AI 대전" and self.game.current_player != self.first_player_var.get():
            self.status_var.set("컴퓨터 차례")
        else:
            self.status_var.set(f"{self.game.current_player} 차례")
        self.score_var.set(f"X 승  {self.scores['X']}     O 승  {self.scores['O']}     무승부  {self.scores['draws']}")
        for index, cell in enumerate(self.cells):
            cell.configure(relief="solid" if index == self.selected_index and not self.game.is_over else "flat")

    def on_arrow(self, direction: str):
        row, column = divmod(self.selected_index, 3)
        if direction == "Left":
            column = (column - 1) % 3
        elif direction == "Right":
            column = (column + 1) % 3
        elif direction == "Up":
            row = (row - 1) % 3
        elif direction == "Down":
            row = (row + 1) % 3
        self.selected_index = row * 3 + column
        self._render()

    def on_enter(self):
        return self.play_cell(self.selected_index)


def main():
    root = tk.Tk()
    TicTacToeApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
