from manim import *
import numpy as np
from pathlib import Path
try:
    from scenes.timeline import Timeline
except ModuleNotFoundError:
    from timeline import Timeline


class E4_1(Scene):
    def construct(self):
        BASE_SCALE = 0.7

        # =========================================================
        # 1. CABECERA
        # =========================================================
        titulo = Tex("Ejercicio propuesto 1", color=YELLOW).scale(BASE_SCALE + 0.06).shift(DOWN*0.5)
        enunciado = Tex(
            r"Esboce la gráfica de $f(x)=\dfrac{2x^2}{x^2-4}+1$."
        ).scale(BASE_SCALE)

        derivada_1 = MathTex(
            r"f'(x)=\frac{-16x}{(x^2-4)^2}"
        ).scale(BASE_SCALE)
        derivada_2 = MathTex(
            r"f''(x)=\frac{48x^2+64}{(x^2-4)^3}"
        ).scale(BASE_SCALE)

        header = VGroup(titulo, enunciado, derivada_1, derivada_2).arrange(
            DOWN, aligned_edge=LEFT, buff=0.14
        )
        header.to_edge(UP, buff=0.25).to_edge(LEFT, buff=0.5)

        # =========================================================
        # 2. EJES Y REFERENCIAS
        # =========================================================
        ax = Axes(
            x_range=[-6, 6, 1],
            y_range=[-8, 9, 1],
            x_length=9.8,
            y_length=5.4,
            axis_config={"include_tip": True},
            x_axis_config={"include_numbers": False},
            y_axis_config={"include_numbers": False},
        )
        ax.to_edge(DOWN, buff=0.45).scale(0.9).shift(RIGHT)

        axis_labels = ax.get_axis_labels(
            x_label=MathTex("x").scale(BASE_SCALE),
            y_label=MathTex("y").scale(BASE_SCALE),
        )

        asintota_x_m2 = DashedLine(
            ax.c2p(-2, -8),
            ax.c2p(-2, 9),
            dash_length=0.09,
            color=GRAY_B,
            stroke_width=2.2,
        )
        asintota_x_2 = DashedLine(
            ax.c2p(2, -8),
            ax.c2p(2, 9),
            dash_length=0.09,
            color=GRAY_B,
            stroke_width=2.2,
        )
        asintota_y_3 = DashedLine(
            ax.c2p(-6, 3),
            ax.c2p(6, 3),
            dash_length=0.09,
            color=GRAY_B,
            stroke_width=2.2,
        )

        t_m2 = MathTex("-2").scale(BASE_SCALE).next_to(ax.c2p(-2, 0), DOWN, buff=0.1)
        t_2 = MathTex("2").scale(BASE_SCALE).next_to(ax.c2p(2, 0), DOWN, buff=0.1)
        t_3 = MathTex("3").scale(BASE_SCALE).next_to(ax.c2p(0, 3), LEFT, buff=0.1)

        # =========================================================
        # 3. CURVA POR TRAMOS
        # =========================================================
        def f(x):
            return (2 * x**2) / (x**2 - 4) + 1

        rama_izq = ax.plot(
            f,
            x_range=[-6, -2.3],
            color=BLUE_E,
            stroke_width=4,
            use_smoothing=True,
        )
        rama_central = ax.plot(
            f,
            x_range=[-1.8, 1.8],
            color=BLUE_E,
            stroke_width=4,
            use_smoothing=True,
        )
        rama_der = ax.plot(
            f,
            x_range=[2.3, 6],
            color=BLUE_E,
            stroke_width=4,
            use_smoothing=True,
        )

        p_centro = Dot(ax.c2p(0, 1), radius=0.05, color=YELLOW)
        e_centro = MathTex("(0,1)").scale(BASE_SCALE).next_to(p_centro, RIGHT, buff=0.12)

        # =========================================================
        # 4. TIMELINE
        # =========================================================
        timeline = [
            {"anims": [Write(titulo)], "run_time": 0.8},
            {"anims": [Write(enunciado)], "run_time": 0.8},
            {"anims": [Write(derivada_1)], "run_time": 0.8},
            {"anims": [Write(derivada_2)], "run_time": 0.8, "wait": 0.3},
            {"anims": [Create(ax), FadeIn(axis_labels)], "run_time": 1.0},
            {
                "anims": [Create(asintota_x_m2), Create(asintota_x_2), Create(asintota_y_3)],
                "run_time": 1.0,
            },
            {"anims": [FadeIn(t_m2), FadeIn(t_2), FadeIn(t_3)], "run_time": 0.5},
            {"anims": [Create(rama_izq)], "run_time": 1.3},
            {"anims": [Create(rama_central)], "run_time": 1.3},
            {"anims": [Create(rama_der)], "run_time": 1.3},
            {"anims": [FadeIn(p_centro), FadeIn(e_centro)], "run_time": 0.7, "wait": 1.8},
        ]

        secuencia = []
        for step in timeline:
            if step.get("anims"):
                secuencia.append(
                    AnimationGroup(
                        *step["anims"],
                        lag_ratio=0.0,
                        run_time=step.get("run_time", 1.0),
                    )
                )
            if "wait" in step and step["wait"] > 0:
                secuencia.append(Wait(step["wait"]))

        repo_root = Path(__file__).resolve().parents[1]
        audio_path = repo_root / "audio" / "E4_1.mp3"
        labels_path = repo_root / "score" / "e4_1.txt"
        tl = Timeline(self, str(audio_path), str(labels_path))

        tl.play_between("duracion_total", Succession(*secuencia))
        tl.wait_until_end()


# Renderizar
# manim -pql scenes/e4_1.py E4_1
