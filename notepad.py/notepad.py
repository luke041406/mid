# notepad.py (수정된 내용)
import tkinter as tk

window = tk.Tk()
window.title("메모장")
window.geometry("600x400")

text_area = tk.Text(window, wrap='word')
text_area.pack(expand=True, fill='both')

window.mainloop()