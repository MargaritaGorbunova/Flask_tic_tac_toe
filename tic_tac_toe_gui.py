import tkinter as tk
from tkinter import messagebox
import requests
import uuid
from datetime import datetime

class TicTacToeGUI:
    def __init__(self, root, game_id=None, is_new_window=False):
        self.root = root
        self.is_new_window = is_new_window
        if not is_new_window:
            self.root.title("Крестики-Нолики")
        self.root.geometry("750x500")
        self.root.configure(bg='#2E0854')
        
        self.game_id = game_id if game_id else str(uuid.uuid4())
        self.url = f"http://127.0.0.1:5000/game/{self.game_id}"
        self.current_board = [[' ']*3 for _ in range(3)]
        self.game_active = True
        self.waiting_for_server = False
        
        self.main_container = tk.Frame(self.root, bg='#2E0854')
        self.main_container.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        self.create_log_panel()
        self.create_game_panel()
        
        self.add_log("Игра создана", "info")
        self.add_log(f"Game ID: {self.game_id[:8]}...", "info")
        self.add_log("Сделайте первый ход (X)", "info")
    
    def create_log_panel(self):
        log_frame = tk.Frame(self.main_container, bg='#4B0082', width=280)
        log_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(0, 10))
        log_frame.pack_propagate(False)
        
        log_title = tk.Label(
            log_frame,
            text="Лог игры",
            font=('Arial', 14, 'bold'),
            bg='#4B0082',
            fg='#DDA0DD'
        )
        log_title.pack(pady=10)
        
        self.log_text = tk.Text(
            log_frame,
            bg='#301934',
            fg='#98FB98',
            font=('Courier', 10),
            wrap=tk.WORD,
            state='disabled',
            height=20,
            relief=tk.FLAT,
            borderwidth=0
        )
        self.log_text.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        self.log_text.tag_config('info', foreground='#98FB98')
        self.log_text.tag_config('move', foreground='#E6E6FA')
        self.log_text.tag_config('computer_move', foreground='#DDA0DD')
        self.log_text.tag_config('error', foreground='#FFB6C1')
        self.log_text.tag_config('victory', foreground='#DDA0DD')
    
    def create_game_panel(self):
        game_frame = tk.Frame(self.main_container, bg='#4B0082')
        game_frame.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True)
        
        self.buttons = [[None for _ in range(3)] for _ in range(3)]
        board_frame = tk.Frame(game_frame, bg='#4B0082')
        board_frame.pack(pady=20)
        
        for i in range(3):
            for j in range(3):
                btn = tk.Button(
                    board_frame,
                    text=' ',
                    font=('Arial', 24, 'bold'),
                    width=5,
                    height=2,
                    bg='#301934',
                    fg='#E6E6FA',
                    activebackground='#4B0082',
                    activeforeground='#98FB98',
                    relief=tk.RAISED,
                    bd=2,
                    command=lambda row=i, col=j: self.make_move(row, col)
                )
                btn.grid(row=i, column=j, padx=2, pady=2)
                self.buttons[i][j] = btn
        
        self.status_label = tk.Label(
            game_frame,
            text="Ваш ход (X)",
            font=('Arial', 14, 'bold'),
            bg='#4B0082',
            fg='#98FB98'
        )
        self.status_label.pack(pady=10)
        
        button_frame = tk.Frame(game_frame, bg='#4B0082')
        button_frame.pack(pady=5)
        
        self.reset_btn = tk.Button(
            button_frame,
            text="Заново",
            command=self.reset_game,
            font=('Arial', 10),
            bg='#301934',
            fg='#DDA0DD',
            activebackground='#4B0082',
            activeforeground='#98FB98',
            relief=tk.RAISED,
            bd=2,
            padx=15,
            pady=5
        )
        self.reset_btn.pack(side=tk.LEFT, padx=5)
        
        self.new_game_btn = tk.Button(
            button_frame,
            text="Новая игра",
            command=self.open_new_game_window,
            font=('Arial', 10),
            bg='#301934',
            fg='#DDA0DD',
            activebackground='#4B0082',
            activeforeground='#98FB98',
            relief=tk.RAISED,
            bd=2,
            padx=15,
            pady=5
        )
        self.new_game_btn.pack(side=tk.LEFT, padx=5)
        
        self.id_label = tk.Label(
            game_frame,
            text=f"Game ID: {self.game_id[:8]}...",
            font=('Arial', 8),
            bg='#4B0082',
            fg='#DDA0DD'
        )
        self.id_label.pack(pady=5)
    
    def add_log(self, message, tag='info'):
        timestamp = datetime.now().strftime("%H:%M:%S")
        formatted_message = f"[{timestamp}] {message}\n"
        
        self.log_text.config(state='normal')
        self.log_text.insert(tk.END, formatted_message, tag)
        self.log_text.see(tk.END)
        self.log_text.config(state='disabled')
    
    def clear_board_display(self):
        for i in range(3):
            for j in range(3):
                self.buttons[i][j].config(text=' ', state='normal', bg='#301934', fg='#E6E6FA')
    
    def reset_game(self):
        self.add_log(f"Перезапуск игры (ID: {self.game_id[:8]}...)", "info")
        
        self.current_board = [[' ']*3 for _ in range(3)]
        self.game_active = True
        self.waiting_for_server = False
        self.clear_board_display()
        
        self.status_label.config(text="Ваш ход (X)", fg='#98FB98')
        
        try:
            response = requests.post(
                self.url,
                json={'board': self.current_board},
                timeout=5
            )
            if response.status_code == 200:
                game = response.json()
                self.current_board = game['board']
                self.update_board()
                self.add_log("Игра перезапущена", "info")
                self.add_log("Сделайте первый ход (X)", "info")
            else:
                self.add_log("Ошибка перезапуска игры", "error")
        except Exception as e:
            self.add_log(f"Ошибка: {str(e)}", "error")
    
    def make_move(self, row, col):
        if not self.game_active:
            self.add_log("Игра окончена, нажмите 'Заново'", "error")
            return
        
        if self.waiting_for_server:
            self.add_log("Подождите, сервер обрабатывает предыдущий ход", "error")
            return
        
        if self.current_board[row][col] != ' ':
            self.add_log(f"Ошибка: клетка ({row}, {col}) уже занята", "error")
            messagebox.showwarning("Ошибка", "Клетка уже занята!")
            return
        
        self.current_board[row][col] = 'X'
        self.buttons[row][col].config(text='X', fg='#98FB98')
        self.add_log(f"Ваш ход: ({row}, {col})", "move")
        
        self.waiting_for_server = True
        self.status_label.config(text="Отправка хода...", fg='#DDA0DD')
        
        try:
            response = requests.post(
                self.url,
                json={'board': self.current_board},
                timeout=5
            )
            
            if response.status_code == 200:
                game = response.json()
                
                old_board = [row[:] for row in self.current_board]
                self.current_board = game['board']
                self.update_board()
                
                computer_move_found = False
                for i in range(3):
                    for j in range(3):
                        if old_board[i][j] != self.current_board[i][j]:
                            if self.current_board[i][j] == 'O':
                                self.add_log(f"Ход компьютера: ({i}, {j})", "computer_move")
                                computer_move_found = True
                            break
                    if computer_move_found:
                        break
                
                if game['is_game_over']:
                    self.end_game(game['winner'])
                else:
                    self.status_label.config(text="Ваш ход (X)", fg='#98FB98')
                
                self.waiting_for_server = False
            else:
                error_msg = response.json().get('error', 'Unknown error')
                self.add_log(f"Ошибка сервера: {error_msg}", "error")
                self.current_board[row][col] = ' '
                self.buttons[row][col].config(text=' ', fg='#E6E6FA')
                self.status_label.config(text="Ваш ход (X)", fg='#98FB98')
                self.waiting_for_server = False
                
        except requests.exceptions.ConnectionError:
            self.add_log("Ошибка: Сервер не запущен", "error")
            self.status_label.config(text="Ошибка подключения", fg='#FFB6C1')
            self.waiting_for_server = False
            messagebox.showerror("Ошибка", "Сервер не запущен!\nЗапустите в другом терминале: python3 main.py")
        except Exception as e:
            self.add_log(f"Ошибка: {str(e)}", "error")
            self.status_label.config(text="Ошибка", fg='#FFB6C1')
            self.waiting_for_server = False
            messagebox.showerror("Ошибка", str(e))
    
    def update_board(self):
        for i in range(3):
            for j in range(3):
                value = self.current_board[i][j]
                if value == 'X':
                    self.buttons[i][j].config(text='X', fg='#98FB98')
                elif value == 'O':
                    self.buttons[i][j].config(text='O', fg='#DDA0DD')
                else:
                    self.buttons[i][j].config(text=' ', fg='#E6E6FA')
    
    def end_game(self, winner):
        self.game_active = False
        for i in range(3):
            for j in range(3):
                self.buttons[i][j].config(state='disabled')
        
        if winner == 'X':
            self.add_log("Победа! Вы выиграли игру!", "victory")
            messagebox.showinfo("Игра окончена", "Вы победили!")
            self.status_label.config(text="Вы победили!", fg='#DDA0DD')
        elif winner == 'O':
            self.add_log("Поражение. Компьютер выиграл.", "victory")
            messagebox.showinfo("Игра окончена", "Компьютер победил!")
            self.status_label.config(text="Компьютер победил!", fg='#DDA0DD')
        else:
            self.add_log("Ничья! Игра закончилась вничью.", "victory")
            messagebox.showinfo("Игра окончена", "Ничья!")
            self.status_label.config(text="Ничья!", fg='#DDA0DD')
    
    def open_new_game_window(self):
        new_window = tk.Toplevel(self.root)
        new_window.title("Крестики-Нолики - Новая игра")
        new_window.geometry("750x500")
        new_window.configure(bg='#2E0854')
        
        new_game = TicTacToeGUI(new_window, game_id=str(uuid.uuid4()), is_new_window=True)
        
        self.add_log("Открыто новое окно игры", "info")

if __name__ == "__main__":
    root = tk.Tk()
    app = TicTacToeGUI(root)
    root.mainloop()