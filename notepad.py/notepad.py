import tkinter as tk
from tkinter import filedialog

# --- 파일 메뉴 기능 함수 ---
def open_file():
    """파일을 열어 텍스트 영역에 표시합니다."""
    filepath = filedialog.askopenfilename(filetypes=[("Text Files", "*.txt"), ("All Files", "*.*")])
    if not filepath:
        return
    text_area.delete(1.0, tk.END)
    with open(filepath, "r", encoding="utf-8") as file:
        text_area.insert(tk.END, file.read())
    window.title(f"메모장 - {filepath}")

def save_file():
    """현재 내용을 파일에 저장합니다."""
    filepath = filedialog.asksaveasfilename(defaultextension="txt", filetypes=[("Text Files", "*.txt"), ("All Files", "*.*")])
    if not filepath:
        return
    with open(filepath, "w", encoding="utf-8") as file:
        file.write(text_area.get(1.0, tk.END))
    window.title(f"메모장 - {filepath}")

# --- 편집 메뉴 기능 함수 ---
# 각 기능은 tkinter의 내장 이벤트 생성 기능을 호출하여 간단히 구현합니다.
def undo():
    text_area.event_generate("<<Undo>>")

def redo():
    text_area.event_generate("<<Redo>>")

def cut():
    text_area.event_generate("<<Cut>>")

def copy():
    text_area.event_generate("<<Copy>>")

def paste():
    text_area.event_generate("<<Paste>>")

def select_all():
    text_area.tag_add("sel", "1.0", "end")
    return "break" # 다른 바인딩과의 충돌 방지

# --- UI 설정 ---
# 1. 기본 윈도우 창 생성
window = tk.Tk()
window.title("메모장")
window.geometry("600x400")

# 2. 메뉴바 생성
menubar = tk.Menu(window)

# 3. 파일 메뉴 생성 및 기능 연결
filemenu = tk.Menu(menubar, tearoff=0)
filemenu.add_command(label="새로 만들기", command=lambda: text_area.delete(1.0, tk.END))
filemenu.add_command(label="열기", command=open_file)
filemenu.add_command(label="저장", command=save_file)
filemenu.add_separator()
filemenu.add_command(label="종료", command=window.quit)
menubar.add_cascade(label="파일", menu=filemenu)

# 4. 편집 메뉴 생성 및 기능 연결
editmenu = tk.Menu(menubar, tearoff=0)
editmenu.add_command(label="실행 취소 (Undo)", command=undo)
editmenu.add_command(label="다시 실행 (Redo)", command=redo)
editmenu.add_separator()
editmenu.add_command(label="잘라내기", command=cut)
editmenu.add_command(label="복사", command=copy)
editmenu.add_command(label="붙여넣기", command=paste)
editmenu.add_separator()
editmenu.add_command(label="모두 선택", command=select_all)
menubar.add_cascade(label="편집", menu=editmenu)

window.config(menu=menubar)

# 5. 텍스트 위젯 추가 (undo/redo 기능을 위해 undo=True 설정)
text_area = tk.Text(window, wrap='word', undo=True)
text_area.pack(expand=True, fill='both')

# 6. 윈도우 창 실행
window.mainloop()