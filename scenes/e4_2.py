from manim import *
import numpy as np
from pathlib import Path
try:
    from scenes.timeline import Timeline
except ModuleNotFoundError:
    from timeline import Timeline


class E4_2(Scene):
    def construct(self):
        BASE_SCALE = 0.7

        # =========================================================
        # 1. CABECERA
        # =========================================================
        titulo = Tex("Ejercicio propuesto 2", color=YELLOW).scale(BASE_SCALE + 0.06).shift(DOWN*0.5)
        enunciado = Tex(
            r"Esboce la gráfica de $f(x)=x^{\frac{2}{3}}(6-x)^{\frac{1}{3}}$."
        ).scale(BASE_SCALE)

        derivada_1 = MathTex(
            r"f'(x)=\frac{4-x}{x^{1/3}(6-x)^{2/3}}"
        ).scale(BASE_SCALE)
        derivada_2 = MathTex(
            r"f''(x)=\frac{-8}{x^{4/3}(6-x)^{5/3}}"
        ).scale(BASE_SCALE)

        header = VGroup(titulo, enunciado, derivada_1, derivada_2).arrange(
            DOWN, aligned_edge=LEFT, buff=0.14
        )
        header.to_edge(UP, buff=0.25).to_edge(LEFT, buff=0.5)

        # =========================================================
        # 2. EJES
        # =========================================================
        ax = Axes(
            x_range=[-4.5, 9, 1],
            y_range=[-3.5, 6.5, 1],
            x_length=9.8,
            y_length=5.3,
            axis_config={"include_tip": True},
            x_axis_config={"include_numbers": False},
            y_axis_config={"include_numbers": False},
        )
        ax.to_edge(DOWN, buff=0.45).shift(RIGHT*1.2).scale(0.9)

        axis_labels = ax.get_axis_labels(
            x_label=MathTex("x").scale(BASE_SCALE),
            y_label=MathTex("y").scale(BASE_SCALE),
        )

        # =========================================================
        # 3. CURVA
        # =========================================================
        def f(x):
            return (np.cbrt(x) ** 2) * np.cbrt(6 - x)

        curva = ax.plot(
            f,
            x_range=[-4.0, 7.0],
            color=BLUE_E,
            stroke_width=4,
            use_smoothing=False,
        )

        p0 = Dot(ax.c2p(0, 0), radius=0.05, color=YELLOW)
        p6 = Dot(ax.c2p(6, 0), radius=0.05, color=YELLOW)
        p4 = Dot(ax.c2p(4, f(4)), radius=0.05, color=YELLOW)

        e0 = MathTex("(0,0)").scale(BASE_SCALE).next_to(p0, DOWN + LEFT, buff=0.1)
        e6 = MathTex("(6,0)").scale(BASE_SCALE).next_to(p6, UP + RIGHT, buff=0.1)
        e4 = MathTex("x=4").scale(BASE_SCALE).next_to(p4, UP, buff=0.1)

        t6 = MathTex("6").scale(BASE_SCALE).next_to(ax.c2p(6, 0), DOWN, buff=0.1)
        t4y = MathTex("4").scale(BASE_SCALE).next_to(ax.c2p(0, 4), LEFT, buff=0.1)

        # =========================================================
        # 4. TIMELINE
        # =========================================================
        timeline = [
            {"anims": [Write(titulo)], "run_time": 0.8},
            {"anims": [Write(enunciado)], "run_time": 0.8},
            {"anims": [Write(derivada_1)], "run_time": 0.8},
            {"anims": [Write(derivada_2)], "run_time": 0.8, "wait": 0.3},
            {"anims": [Create(ax), FadeIn(axis_labels)], "run_time": 1.0},
            {"anims": [Create(curva)], "run_time": 2.0},
            {"anims": [FadeIn(p0), FadeIn(p6), FadeIn(p4)], "run_time": 0.7},
            {"anims": [FadeIn(e0), FadeIn(e6), FadeIn(e4)], "run_time": 0.7},
            {"anims": [FadeIn(t6), FadeIn(t4y)], "run_time": 0.5, "wait": 1.8},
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
        audio_path = repo_root / "audio" / "E4_2.mp3"
        labels_path = repo_root / "score" / "e4_2.txt"
        tl = Timeline(self, str(audio_path), str(labels_path))

        tl.play_between("duracion_total", Succession(*secuencia))
        tl.wait_until_end()


# Renderizar
# manim -pql scenes/e4_2.py E4_2
