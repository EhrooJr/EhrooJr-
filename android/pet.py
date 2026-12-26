import math
import random
import tkinter as tk


class EhrooJrPet:
    def __init__(self, root: tk.Tk):
        self.root = root
        self.size = 180
        self.x = 140
        self.y = 140
        self.dx = 1.8
        self.dy = 0.0
        self.mode = "wander"  # wander | idle | sleep | happy
        self.frame = 0
        self.blink_timer = 0
        self.is_blinking = False
        self.dragging = False
        self.drag_offset_x = 0
        self.drag_offset_y = 0

        self.root.title("Ehroo Jr")
        self.root.overrideredirect(True)
        self.root.attributes("-topmost", True)
        self.root.configure(bg="#0f131a")

        # Transparent-style background on Windows/macOS where supported
        try:
            self.root.wm_attributes("-transparentcolor", "#0f131a")
        except tk.TclError:
            pass

        self.root.geometry(f"{self.size}x{self.size}+{self.x}+{self.y}")

        self.canvas = tk.Canvas(
            root,
            width=self.size,
            height=self.size,
            bg="#0f131a",
            highlightthickness=0,
        )
        self.canvas.pack()

        self.menu = tk.Menu(root, tearoff=0)
        self.menu.add_command(label="Wander", command=lambda: self.set_mode("wander"))
        self.menu.add_command(label="Idle", command=lambda: self.set_mode("idle"))
        self.menu.add_command(label="Happy", command=lambda: self.set_mode("happy"))
        self.menu.add_command(label="Sleep", command=lambda: self.set_mode("sleep"))
        self.menu.add_separator()
        self.menu.add_command(label="Quit", command=self.root.destroy)

        self.canvas.bind("<ButtonPress-1>", self.on_press)
        self.canvas.bind("<B1-Motion>", self.on_drag)
        self.canvas.bind("<ButtonRelease-1>", self.on_release)
        self.canvas.bind("<Double-Button-1>", self.on_pet)
        self.canvas.bind("<Button-3>", self.on_right_click)
        self.canvas.bind("<Button-2>", self.on_right_click)

        self.update_loop()

    def set_mode(self, mode: str):
        self.mode = mode
        if mode == "wander" and self.dx == 0:
            self.dx = random.choice([-2.0, 2.0])

    def on_press(self, event):
        self.dragging = True
        self.drag_offset_x = event.x
        self.drag_offset_y = event.y

    def on_drag(self, event):
        self.x = self.root.winfo_x() + event.x - self.drag_offset_x
        self.y = self.root.winfo_y() + event.y - self.drag_offset_y
        self.clamp_to_screen()
        self.root.geometry(f"{self.size}x{self.size}+{self.x}+{self.y}")

    def on_release(self, _event):
        self.dragging = False

    def on_pet(self, _event):
        self.set_mode("happy")
        self.root.after(2200, lambda: self.set_mode("wander") if self.mode == "happy" else None)

    def on_right_click(self, event):
        try:
            self.menu.tk_popup(event.x_root, event.y_root)
        finally:
            self.menu.grab_release()

    def clamp_to_screen(self):
        sw = self.root.winfo_screenwidth()
        sh = self.root.winfo_screenheight()
        self.x = max(0, min(self.x, sw - self.size))
        self.y = max(0, min(self.y, sh - self.size))

    def step_physics(self):
        if self.dragging:
            return

        sw = self.root.winfo_screenwidth()
        sh = self.root.winfo_screenheight()

        if self.mode == "wander":
            self.x += int(round(self.dx))
            if self.x <= 0:
                self.x = 0
                self.dx = abs(self.dx)
            elif self.x + self.size >= sw:
                self.x = sw - self.size
                self.dx = -abs(self.dx)

            if random.random() < 0.008:
                self.set_mode("idle")
                self.root.after(1800, lambda: self.set_mode("wander") if self.mode == "idle" else None)
        elif self.mode == "happy":
            hop = int(round(math.sin(self.frame * 0.45) * 4))
            self.y = max(0, min(sh - self.size, self.y + hop))

        self.clamp_to_screen()
        self.root.geometry(f"{self.size}x{self.size}+{self.x}+{self.y}")

    def draw(self):
        self.canvas.delete("all")
        bob = math.sin(self.frame * 0.14) * 4
        if self.mode == "sleep":
            bob *= 0.4

        # Shadow
        self.canvas.create_oval(42, 152, 138, 170, fill="#1e2636", outline="")

        # Ears
        ear_lift = -6 if self.mode == "happy" else 0
        self.canvas.create_polygon(46, 62 + bob, 36, 22 + bob + ear_lift, 72, 48 + bob,
                                   fill="#3b82f6", outline="#dbeafe", width=2)
        self.canvas.create_polygon(134, 62 + bob, 144, 22 + bob + ear_lift, 108, 48 + bob,
                                   fill="#3b82f6", outline="#dbeafe", width=2)

        # Body
        body_color = "#60a5fa" if self.mode == "happy" else "#3b82f6"
        self.canvas.create_oval(32, 42 + bob, 148, 154 + bob,
                                fill=body_color, outline="#dbeafe", width=3)

        # Belly patch
        self.canvas.create_oval(58, 96 + bob, 122, 144 + bob, fill="#bfdbfe", outline="")

        # Blink logic
        self.blink_timer += 1
        if self.blink_timer > 95:
            self.is_blinking = True
        if self.blink_timer > 103:
            self.is_blinking = False
            self.blink_timer = 0

        # Eyes
        if self.mode == "sleep":
            self.canvas.create_line(58, 86 + bob, 78, 86 + bob, fill="#0f131a", width=3, capstyle="round")
            self.canvas.create_line(102, 86 + bob, 122, 86 + bob, fill="#0f131a", width=3, capstyle="round")
            self.canvas.create_text(142, 34 + bob, text="zZz", fill="#93c5fd", font=("Segoe UI", 11, "bold"))
        elif self.is_blinking:
            self.canvas.create_line(58, 86 + bob, 78, 86 + bob, fill="#0f131a", width=3, capstyle="round")
            self.canvas.create_line(102, 86 + bob, 122, 86 + bob, fill="#0f131a", width=3, capstyle="round")
        else:
            look_x = 4 if self.dx > 0 else (-4 if self.dx < 0 else 0)
            self.canvas.create_oval(60 + look_x, 73 + bob, 76 + look_x, 97 + bob, fill="#0f131a")
            self.canvas.create_oval(104 + look_x, 73 + bob, 120 + look_x, 97 + bob, fill="#0f131a")
            self.canvas.create_oval(63 + look_x, 76 + bob, 68 + look_x, 82 + bob, fill="#ffffff")
            self.canvas.create_oval(107 + look_x, 76 + bob, 112 + look_x, 82 + bob, fill="#ffffff")

        # Mouth
        if self.mode == "happy":
            self.canvas.create_arc(74, 94 + bob, 106, 122 + bob,
                                   start=180, extent=180, fill="#fb7185", outline="#0f131a", width=2)
        elif self.mode == "sleep":
            self.canvas.create_oval(85, 103 + bob, 95, 112 + bob, outline="#0f131a", width=2)
        else:
            self.canvas.create_arc(78, 96 + bob, 102, 112 + bob,
                                   start=195, extent=150, style="arc", outline="#0f131a", width=2.5)

        # Waving paw in happy/idle mode
        if self.mode in ("happy", "idle"):
            wave = math.sin(self.frame * 0.35) * 10
            self.canvas.create_oval(140, 96 + bob + wave, 166, 120 + bob + wave,
                                    fill=body_color, outline="#dbeafe", width=2)

    def update_loop(self):
        self.frame += 1
        self.step_physics()
        self.draw()
        self.root.after(30, self.update_loop)


if __name__ == "__main__":
    root = tk.Tk()
    EhrooJrPet(root)
    root.mainloop()
