from manim import *
from pathlib import Path
import numpy as np
try:
    from scenes.timeline import Timeline
except ModuleNotFoundError:
    from timeline import Timeline


class E1_3(Scene):
    def construct(self):
        BASE_SCALE = 0.7

        # =========================================================
        # 1. EJE Y FUNCIONES
        # =========================================================
        ax = Axes(
            x_range=[-1, 9, 1],
            y_range=[-3.5, 8, 1],
            axis_config={"include_tip": True},
        ).scale(0.8).to_edge(DOWN)

        def f(x):
            return 2 * np.sin(x - 2) + 0.1 * (x - 5) ** 2 + 4.5

        def fp(x):
            return 2 * np.cos(x - 2) + 0.2 * (x - 5)

        def fpp(x):
            return -2 * np.sin(x - 2) + 0.2

        curva_f = ax.plot(f, x_range=[-0.5, 7.5], color=BLUE)
        curva_fp = ax.plot(fp, x_range=[-0.5, 7.5], color=GREEN)
        curva_fpp = ax.plot(fpp, x_range=[-0.5, 7.5], color=ORANGE)
        eje_cero = ax.plot(lambda x: 0, x_range=[0, 9], color=GRAY, stroke_width=2)

        label_f = MathTex("f(x)", color=BLUE).scale(BASE_SCALE).next_to(
            ax.c2p(7.4, f(7.4)), RIGHT
        )
        label_fp = MathTex("f'(x)", color=GREEN).scale(BASE_SCALE).next_to(
            ax.c2p(7.4, fp(7.4)), RIGHT
        ).shift(UP * 0.2)
        label_fpp = MathTex("f''(x)", color=ORANGE).scale(BASE_SCALE).next_to(
            ax.c2p(7.4, fpp(7.4)), RIGHT
        ).shift(DOWN * 0.2)

        # =========================================================
        # 2. PUNTOS NOTABLES
        # =========================================================
        extremos_x = [0.85, 2.1, 3.41, 5.0, 6.52]
        etiquetas_extremos = ["A", "B", "C", "D", "E"]
        etiquetas_coor_x = ["c1", "c2", "c3", "c4", "c5"]

        puntos_criticos = VGroup()
        for px, nombre in zip(extremos_x, etiquetas_extremos):
            d = Dot(ax.c2p(px, f(px)), color=YELLOW, radius=0.08)
            t = Text(nombre, font_size=18).next_to(d, UP, buff=0.1)
            puntos_criticos.add(VGroup(d, t))

        puntos_eje_x = VGroup()
        for px, nombre in zip(extremos_x, etiquetas_coor_x):
            d = Dot(ax.c2p(px, 0), color=WHITE, radius=0.08)
            t = Text(nombre, font_size=18).next_to(d, DOWN, buff=0.1)
            puntos_eje_x.add(VGroup(d, t))

        lineas_v = VGroup()
        for i in range(len(extremos_x)):
            lineas_v.add(
                DashedLine(
                    puntos_eje_x[i][0].get_center(),
                    puntos_criticos[i][0].get_center(),
                    dash_length=0.06,
                )
            )

        # =========================================================
        # 3. TIMELINE SINCRONIZADA (SIN LAYOUT)
        # =========================================================
        repo_root = Path(__file__).resolve().parents[1]
        audio_path = repo_root / "audio" / "E1-3.mp3"
        labels_path = repo_root / "score" / "e1_3.txt"
        tl = Timeline(self, str(audio_path), str(labels_path))

        pasos = [
            AnimationGroup(Create(ax), Create(eje_cero), lag_ratio=0.0, run_time=1.2),
            AnimationGroup(
                Create(curva_f),
                FadeIn(label_f),
                Create(curva_fp),
                FadeIn(label_fp),
                Create(curva_fpp),
                FadeIn(label_fpp),
                lag_ratio=0.0,
                run_time=3.5,
            ),
        ]

        for i in range(len(extremos_x)):
            pasos.append(
                Succession(
                    AnimationGroup(
                        Create(puntos_eje_x[i]),
                        Create(puntos_criticos[i]),
                        lag_ratio=0.0,
                        run_time=0.8,
                    ),
                    Create(lineas_v[i], run_time=0.45),
                )
            )

        pasos.append(Wait(1.0))
        secuencia = Succession(*pasos)

        tl.play_between("duracion_total", secuencia)
        tl.wait_until_end()


# Renderizar
# manim -pqm scenes/e1_3.py E1_3

