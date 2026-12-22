
import tkinter as tk
import math
import time

WIDTH = 900
HEIGHT = 500

root = tk.Tk()
root.title("Idle and Walking Animation")

canvas = tk.Canvas(root, width=WIDTH, height=HEIGHT, bg="#dceefa")
canvas.pack()

x = WIDTH // 2
direction = 1
speed = 220
keys = set()
phase = 0
last_time = time.perf_counter()


def key_down(event):
    keys.add(event.keysym.lower())


def key_up(event):
    keys.discard(event.keysym.lower())


root.bind("<KeyPress>", key_down)
root.bind("<KeyRelease>", key_up)
canvas.focus_set()


def draw_person(cx, base_y, face, walking, phase, breathe):
    def p(lx, ly):
        return cx + lx * face, base_y + ly + breathe

    canvas.create_oval(cx - 24, base_y - 4, cx + 24, base_y + 5,
                       fill="#aab5bd", outline="")

    # Koka
    x1, y1 = p(-17, -112)
    x2, y2 = p(17, -78)
    canvas.create_oval(min(x1, x2), y1, max(x1, x2), y2,
                       fill="#f0bf91", outline="#754b36", width=2)

    # Floket
    x1, y1 = p(-17, -112)
    x2, y2 = p(17, -99)
    canvas.create_arc(min(x1, x2), y1, max(x1, x2), y2,
                      start=0, extent=180, fill="#49352c",
                      outline="#49352c")

    # Syri
    ex, ey = p(face * 8, -96)
    canvas.create_oval(ex - 2, ey - 2, ex + 2, ey + 2,
                       fill="#252525", outline="")

    # Trupi
    points = [p(-12, -77), p(12, -77), p(15, -31), p(-15, -31)]
    flat = [v for point in points for v in point]
    canvas.create_polygon(*flat, fill="#3979ad",
                          outline="#244e70", width=2)

    # Kembet
    for side in (-1, 1):
        hip_x = side * 7

        if walking:
            angle = math.sin(phase) * 0.65 * (-side)
        else:
            angle = 0

        ankle_x = hip_x + math.sin(angle) * 34
        ankle_y = -30 + math.cos(angle) * 34

        a = p(hip_x, -31)
        b = p(ankle_x, ankle_y)

        canvas.create_line(*a, *b, fill="#303d55",
                           width=9, capstyle=tk.ROUND)

        foot = p(ankle_x + 10, ankle_y)
        canvas.create_line(*b, *foot, fill="#292929",
                           width=9, capstyle=tk.ROUND)

    # Duart
    for side in (-1, 1):
        if walking:
            angle = math.sin(phase) * 0.55 * side
        else:
            angle = 0.08 * math.sin(phase)

        shoulder_x = side * 11
        hand_x = shoulder_x + math.sin(angle) * 27
        hand_y = -69 + math.cos(angle) * 27

        a = p(shoulder_x, -69)
        b = p(hand_x, hand_y)

        canvas.create_line(*a, *b, fill="#f0bf91",
                           width=7, capstyle=tk.ROUND)


def update():
    global x, direction, phase, last_time

    now = time.perf_counter()
    dt = min(now - last_time, 0.05)
    last_time = now

    moving = False

    if "left" in keys or "a" in keys:
        direction = -1
        moving = True
    elif "right" in keys or "d" in keys:
        direction = 1
        moving = True

    if moving:
        x += direction * speed * dt
        x = max(35, min(WIDTH - 35, x))
        phase += dt * 10
    else:
        phase += dt * 2

    canvas.delete("all")

    canvas.create_rectangle(0, 390, WIDTH, HEIGHT,
                            fill="#8cbd78", outline="")

    canvas.create_line(0, 390, WIDTH, 390,
                       fill="#557d48", width=3)

    breathe = math.sin(phase * 2) * 2 if not moving else 0

    draw_person(x, 390, direction, moving, phase, breathe)

    status = "WALKING" if moving else "IDLE"

    canvas.create_text(450, 35, text=status,
                       font=("Arial", 22, "bold"),
                       fill="#29445b")

    canvas.create_text(450, 465,
                       text="Use LEFT / RIGHT or A / D to move",
                       font=("Arial", 13),
                       fill="#29445b")

    root.after(16, update)


update()
root.mainloop()
