import matplotlib
matplotlib.use("Agg")

import matplotlib.pyplot as plt
import numpy as np


INK = "#1a3a8f"


# ============================================================
# DIAGRAM 1 : String LOM
# ============================================================

with plt.xkcd(scale=0.6, length=150, randomness=3):

    fig, ax = plt.subplots(figsize=(5.5, 4))

    ax.set_xlim(-1, 7)
    ax.set_ylim(-3.5, 2)
    ax.axis("off")

    L = np.array([0, 1.2])
    M = np.array([6, 1.2])
    O = np.array([2.6, -2.6])

    # ---------- Wall hatching at L ----------
    ax.plot(
        [L[0] - 0.35, L[0]],
        [L[1] + 0.5, L[1]],
        color=INK,
        lw=2
    )

    for i in range(6):
        ax.plot(
            [L[0] - 0.35 + 0.06 * i,
             L[0] - 0.35 + 0.06 * i + 0.1],
            [L[1] + 0.5 - 0.09 * i,
             L[1] + 0.5 - 0.09 * i - 0.15],
            color=INK,
            lw=1
        )

    # ---------- Wall hatching at M ----------
    ax.plot(
        [M[0], M[0] + 0.35],
        [M[1] + 0.5, M[1]],
        color=INK,
        lw=2
    )

    for i in range(6):
        ax.plot(
            [M[0] + 0.06 * i,
             M[0] + 0.06 * i + 0.1],
            [M[1] + 0.5 - 0.09 * i,
             M[1] + 0.5 - 0.09 * i - 0.15],
            color=INK,
            lw=1
        )

    # ---------- Dashed horizontal LM ----------
    ax.plot(
        [L[0], M[0]],
        [L[1], M[1]],
        "--",
        color="gray",
        lw=1.3
    )

    # ---------- Strings ----------
    ax.plot(
        [L[0], O[0]],
        [L[1], O[1]],
        color=INK,
        lw=2.2
    )

    ax.plot(
        [M[0], O[0]],
        [M[1], O[1]],
        color=INK,
        lw=2.2
    )

    # ---------- Vertical dashed line at O ----------
    ax.plot(
        [O[0], O[0]],
        [O[1], L[1]],
        "--",
        color="gray",
        lw=1.2
    )

    # ---------- Force P ----------
    Pdir = np.array([-0.135, -0.99])
    Pend = O + 1.7 * Pdir

    ax.annotate(
        "",
        xy=Pend,
        xytext=O,
        arrowprops=dict(
            arrowstyle="->",
            color="crimson",
            lw=2.4
        )
    )

    # ---------- Labels ----------
    ax.text(
        L[0] - 0.55,
        L[1] + 0.15,
        "L",
        fontsize=15,
        color=INK
    )

    ax.text(
        M[0] + 0.2,
        M[1] + 0.15,
        "M",
        fontsize=15,
        color=INK
    )

    ax.text(
        O[0] - 0.15,
        O[1] - 0.5,
        "O",
        fontsize=15,
        color=INK
    )

    ax.text(
        L[0] + 0.55,
        L[1] - 0.35,
        "45°",
        fontsize=13,
        color=INK
    )

    ax.text(
        M[0] - 0.85,
        M[1] - 0.35,
        "30°",
        fontsize=13,
        color=INK
    )

    ax.text(
        O[0] + 0.12,
        O[1] + 0.75,
        r"$\theta$",
        fontsize=13,
        color=INK
    )

    ax.text(
        Pend[0] - 0.55,
        Pend[1] - 0.05,
        "P",
        fontsize=14,
        color="crimson"
    )

    plt.tight_layout()

    plt.savefig(
        "fig1.png",
        dpi=200,
        transparent=True,
        bbox_inches="tight"
    )

    plt.close()


# ============================================================
# DIAGRAM 1b : Force Triangle
# ============================================================

with plt.xkcd(scale=0.6, length=150, randomness=3):

    fig, ax = plt.subplots(figsize=(4.2, 4.2))

    ax.set_xlim(-2.5, 2.5)
    ax.set_ylim(-3, 1.5)
    ax.axis("off")

    O = np.array([0, 0])

    A = O + np.array([
        -100 * np.cos(np.radians(45)),
         100 * np.sin(np.radians(45))
    ]) / 60

    B = A + np.array([
        100 * np.cos(np.radians(30)),
        100 * np.sin(np.radians(30))
    ]) / 60

    # First vector
    ax.annotate(
        "",
        xy=A,
        xytext=O,
        arrowprops=dict(
            arrowstyle="->",
            color=INK,
            lw=2.2
        )
    )

    # Second vector
    ax.annotate(
        "",
        xy=B,
        xytext=A,
        arrowprops=dict(
            arrowstyle="->",
            color=INK,
            lw=2.2
        )
    )

    # Force P
    ax.annotate(
        "",
        xy=O,
        xytext=B,
        arrowprops=dict(
            arrowstyle="->",
            color="crimson",
            lw=2.4
        )
    )

    ax.text(
        A[0] - 0.9,
        A[1] + 0.1,
        "T(OL) = 100 N",
        fontsize=11,
        color=INK
    )

    ax.text(
        (A[0] + B[0]) / 2 + 0.1,
        (A[1] + B[1]) / 2 + 0.3,
        "T(OM) = 100 N",
        fontsize=11,
        color=INK
    )

    ax.text(
        B[0] / 2 - 0.3,
        B[1] / 2 - 1.0,
        "P = 121.8 N",
        fontsize=12,
        color="crimson"
    )

    plt.tight_layout()

    plt.savefig(
        "fig1b.png",
        dpi=200,
        transparent=True,
        bbox_inches="tight"
    )

    plt.close()


# ============================================================
# DIAGRAM 2 : Cable ABCD
# ============================================================

with plt.xkcd(scale=0.6, length=150, randomness=3):

    fig, ax = plt.subplots(figsize=(6, 4.6))

    ax.set_xlim(-1, 10)
    ax.set_ylim(-6, 1.5)
    ax.axis("off")

    A = np.array([0, 0])
    D = np.array([9, 0])
    B = np.array([3, -4])
    C = np.array([6, -2.25])

    # ---------- Wall supports ----------
    for point in (A, D):

        ax.plot(
            [point[0] - 0.3, point[0]],
            [point[1] + 0.4, point[1]],
            color=INK,
            lw=2
        )

        for i in range(5):

            ax.plot(
                [
                    point[0] - 0.3 + 0.06 * i,
                    point[0] - 0.3 + 0.06 * i + 0.09
                ],
                [
                    point[1] + 0.4 - 0.08 * i,
                    point[1] + 0.4 - 0.08 * i - 0.13
                ],
                color=INK,
                lw=1
            )

    # ---------- Horizontal reference ----------
    ax.plot(
        [A[0], D[0]],
        [A[1], D[1]],
        "--",
        color="gray",
        lw=1.2
    )

    # ---------- Cable ----------
    ax.plot(
        [A[0], B[0]],
        [A[1], B[1]],
        color=INK,
        lw=2.2
    )

    ax.plot(
        [B[0], C[0]],
        [B[1], C[1]],
        color=INK,
        lw=2.2
    )

    ax.plot(
        [C[0], D[0]],
        [C[1], D[1]],
        color=INK,
        lw=2.2
    )

    # ---------- Vertical dashed lines ----------
    ax.plot(
        [B[0], B[0]],
        [B[1], A[1]],
        "--",
        color="gray",
        lw=1
    )

    ax.plot(
        [C[0], C[0]],
        [C[1], A[1]],
        "--",
        color="gray",
        lw=1
    )

    # ---------- Weight box at B ----------
    ax.add_patch(
        plt.Rectangle(
            (B[0] - 0.4, B[1] - 1.1),
            0.8,
            0.7,
            fill=False,
            ec=INK,
            lw=2
        )
    )

    ax.plot(
        [B[0], B[0]],
        [B[1], B[1] - 0.4],
        color=INK,
        lw=2
    )

    ax.text(
        B[0] - 0.18,
        B[1] - 0.95,
        "W",
        fontsize=13,
        color=INK
    )

    # ---------- 400 N force at C ----------
    ax.annotate(
        "",
        xy=(C[0] + 1.6, C[1]),
        xytext=C,
        arrowprops=dict(
            arrowstyle="->",
            color="crimson",
            lw=2.3
        )
    )

    ax.text(
        C[0] + 1.6,
        C[1] + 0.15,
        "400 N",
        fontsize=12,
        color="crimson"
    )

    # ---------- Labels ----------
    ax.text(
        A[0] - 0.4,
        A[1] + 0.25,
        "A",
        fontsize=14,
        color=INK
    )

    ax.text(
        D[0] + 0.15,
        D[1] + 0.25,
        "D",
        fontsize=14,
        color=INK
    )

    ax.text(
        B[0] - 0.5,
        B[1] - 0.15,
        "B",
        fontsize=14,
        color=INK
    )

    ax.text(
        C[0] + 0.15,
        C[1] + 0.15,
        "C",
        fontsize=14,
        color=INK
    )

    # ---------- Dimensions ----------
    ax.text(1.3, 0.2, "12 cm", fontsize=11, color=INK)
    ax.text(4.3, 0.2, "12 cm", fontsize=11, color=INK)
    ax.text(7.3, 0.2, "12 cm", fontsize=11, color=INK)

    ax.text(9.3, -1.2, "9 cm", fontsize=11, color=INK)
    ax.text(6.3, -3.3, "7 cm", fontsize=11, color=INK)

    plt.tight_layout()

    plt.savefig(
        "fig2.png",
        dpi=200,
        transparent=True,
        bbox_inches="tight"
    )

    plt.close()


# ============================================================
# DIAGRAM 3 : Two Spheres in Corner
# ============================================================

with plt.xkcd(scale=0.5, length=140, randomness=3):

    fig, ax = plt.subplots(figsize=(5.5, 5.5))

    ax.set_xlim(-1.5, 8)
    ax.set_ylim(-1.5, 8)
    ax.axis("off")
    ax.set_aspect("equal")

    O1 = np.array([0, 0])
    O2 = np.array([3.2, 3.58])

    R1 = 3.6
    R2 = 1.2

    # ---------- Walls ----------
    left_wall_x = O1[0] - R1
    right_wall_x = left_wall_x + 8.0

    ax.plot(
        [left_wall_x, left_wall_x],
        [-1, 7],
        color=INK,
        lw=2.4
    )

    ax.plot(
        [right_wall_x, right_wall_x],
        [-1, 7],
        color=INK,
        lw=2.4
    )

    # ---------- Big sphere ----------
    theta = np.linspace(0, 2 * np.pi, 200)

    ax.plot(
        O1[0] + R1 * np.cos(theta),
        O1[1] + R1 * np.sin(theta) + R1 - 0.1,
        color=INK,
        lw=2.2
    )

    # ---------- Small sphere ----------
    ax.plot(
        O2[0] + R2 * np.cos(theta),
        O2[1] + R2 * np.sin(theta) + R1 - 0.1,
        color=INK,
        lw=2.2
    )

    # ---------- Labels ----------
    ax.text(
        O1[0] - 0.3,
        O1[1] + R1 - 0.25,
        "O1",
        fontsize=12,
        color=INK
    )

    ax.text(
        O2[0] - 0.3,
        O2[1] + R1 - 0.35,
        "O2",
        fontsize=12,
        color=INK
    )

    plt.tight_layout()

    plt.savefig(
        "fig3_raw.png",
        dpi=200,
        transparent=True,
        bbox_inches="tight"
    )

    plt.close()


print("All diagrams created successfully!")