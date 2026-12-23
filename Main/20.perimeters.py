import matplotlib.pyplot as plt
from matplotlib.patches import Wedge
from matplotlib.widgets import Button
import random
import math

pi = 3.14


def add_text(ax, x, y, text, rotation=0):
    ax.text(x, y, text,
            ha="center",
            va="center",
            rotation=rotation,
            fontsize=16)


def shapeA(ax):
    w = random.randint(8, 14)
    d = random.choice([4, 6, 8])

    r = d / 2
    xs = [0, w, w, 0, 0]
    ys = [0, 0, d, d, 0]

    ax.plot(xs, ys, "k", linewidth=2)
    ax.fill(xs, ys, "lightblue", alpha=0.3)
    ax.add_patch(
        Wedge(
            center=(w, r),
            r=r,
            theta1=-90,
            theta2=90,
            linewidth=2,
            facecolor="lightblue",
            edgecolor="black",
            alpha=0.3
        )
    )
    ax.plot([w, w], [0, d], color="white", linewidth=2)
    ax.plot([w, w], [0, d], "k--", linewidth=2)
    add_text(ax, w/2, -0.8, f"{w} cm")
    add_text(ax, -0.8, d/2, f"{d} cm", 90)

    perimeter = 2*w + d + pi*r
    area = w*d + pi * r**2 / 2
    return perimeter, area


def shapeB(ax):
    m = 0.3
    w = random.randint(12, 18)
    h = random.randint(8, 12)
    # at most w//2 - 1, so that neither notch can have zero width
    w1 = random.randint(2, w//2 - 1)
    w2 = random.randint(2, w//2 - 1)
    w3 = random.randint(2, w//2 - 1)
    w4 = random.randint(2, w//2 - 1)
    h1 = random.randint(2, w//5)
    h2 = random.randint(2, w//5)

    points = [
        (0, 0),
        (w1, 0),
        (w1, h1),
        (w-w2, h1),
        (w-w2, 0),
        (w, 0),
        (w, h),
        (w-w4, h),
        (w-w4, h-h2),
        (w3, h-h2),
        (w3, h),
        (0, h),
        (0, 0)
    ]

    xs, ys = zip(*points)
    ax.plot(xs, ys, "k")
    ax.fill(xs, ys, color="lightblue", alpha=0.5)

    for i, (p1, p2) in enumerate(zip(points, points[1:])):
        if i in [3, 9, 11]:    # these sides are not labelled
            continue
        p = [(p1[0]+p2[0])/2, (p1[1]+p2[1])/2]
        if p1[0] == p2[0]:     # vertical side
            text = f"{abs(p2[1] - p1[1])}cm"
            p[0] += m
        else:                  # horizontal side
            text = f"{abs(p2[0] - p1[0])}cm"
            p[1] += m
        add_text(ax, *p, text)

    perimeter = 2 * (w + h + h1 + h2)
    area = w*h - (w-w1-w2)*h1 - (w-w3-w4)*h2
    return perimeter, area


def shapeC(ax):
    w = random.randint(8, 14)
    h = random.randint(4, 7)
    s = random.randint(w//2 + 1, w//2 + 4)
    t = math.sqrt(s**2 - (w/2)**2)    # height of triangle

    points = [
        (0, 0),
        (w, 0),
        (w, h),
        (w/2, h + t),
        (0, h),
        (0, 0)
    ]

    xs, ys = zip(*points)
    ax.plot(xs, ys, "k")
    ax.fill(xs, ys, color="lightblue", alpha=0.5)

    add_text(ax, w/2, -0.8, f"{w} cm")
    add_text(ax, -0.8, h/2, f"{h} cm", 90)

    # Both sloping sides are equal
    add_text(ax, w/4 - 0.5, h + t/2 + 0.7, f"{s} cm")
    add_text(ax, 3*w/4 + 0.5, h + t/2 + 0.7, f"{s} cm")

    perimeter = w + 2*h + 2*s
    area = w*h + w*t/2
    return perimeter, area


# -----------------------------
# Window, buttons and questions
# -----------------------------

fig, ax = plt.subplots(figsize=(7, 6))
fig.subplots_adjust(bottom=0.22)   # make room for the buttons

area_text = fig.text(0.3, 0.15, "", ha="center", fontsize=14)
perimeter_text = fig.text(0.7, 0.15, "", ha="center", fontsize=14)

area_button = Button(fig.add_axes([0.2, 0.04, 0.2, 0.07]), "Area")
perimeter_button = Button(fig.add_axes([0.6, 0.04, 0.2, 0.07]), "Perimeter")


def new_question():
    ax.clear()

    shape = random.choice([shapeA, shapeB, shapeC])
    perimeter, area = shape(ax)

    ax.set_aspect("equal")
    ax.autoscale_view()
    ax.axis("off")

    area_text.set_text(f"Area = {area:.2f} cm²")
    perimeter_text.set_text(f"Perimeter = {perimeter:.2f} cm")
    area_text.set_visible(False)
    perimeter_text.set_visible(False)

    fig.canvas.draw_idle()


def toggle(text):
    text.set_visible(not text.get_visible())
    fig.canvas.draw_idle()


def background_click(event):
    if event.button != 1:
        return
    # ignore clicks on the buttons
    if event.inaxes in (area_button.ax, perimeter_button.ax):
        return
    # ignore clicks on the shape
    if any(patch.contains(event)[0] for patch in ax.patches):
        return
    # ignore clicks while zooming or panning
    toolbar = fig.canvas.toolbar
    if toolbar is not None and toolbar.mode:
        return
    new_question()


area_button.on_clicked(lambda event: toggle(area_text))
perimeter_button.on_clicked(lambda event: toggle(perimeter_text))
fig.canvas.mpl_connect("button_press_event", background_click)

new_question()
plt.show()
