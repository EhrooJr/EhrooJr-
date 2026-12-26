import tkinter as tk

FOLLOW_CURSOR = False  # kept off on purpose

root = tk.Tk()
root.title("Ehroo Jr")
root.overrideredirect(True)
root.attributes("-topmost", True)
root.geometry("160x160+120+120")

canvas = tk.Canvas(root, width=160, height=160, bg="#141821", highlightthickness=0)
canvas.pack()
canvas.create_oval(25, 35, 135, 135, fill="#4f8cff", outline="#dce8ff", width=3)
canvas.create_oval(52, 65, 68, 85, fill="#141821")
canvas.create_oval(92, 65, 108, 85, fill="#141821")

dx = 2
def tick():
    global dx
    x = root.winfo_x() + dx
    y = root.winfo_y()
    if x <= 0 or x + 160 >= root.winfo_screenwidth():
        dx *= -1
    root.geometry(f"160x160+{x}+{y}")
    root.after(30, tick)

tick()
root.mainloop()
