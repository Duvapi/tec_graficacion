from manim import *
import numpy as np
from pathlib import Path
try:
    from scenes.timeline import Timeline
except ModuleNotFoundError:
    from timeline import Timeline


class E4_4(Scene):
    def construct(self):
        BASE_SCALE = 0.7

        # =========================================================
        # 1. CABECERA
        # =========================================================
        titulo = Tex("Ejercicio propuesto 3", color=YELLOW).scale(BASE_SCALE + 0.08).shift(DOWN*0.5)
        subtitulo = Tex(
            r"Extensión periódica de $f(x)=\sin x+\cos(2x)$"
        ).scale(BASE_SCALE)

        header = VGroup(titulo, subtitulo).arrange(DOWN, aligned_edge=LEFT, buff=0.12)
        header.to_edge(UP, buff=0.25).to_edge(LEFT, buff=0.45)

        # =========================================================
        # 2. FUNCIÓN Y ETAPAS DE REESCALADO
        # =========================================================
        def f(x):
            return np.sin(x) + np.cos(2 * x)

        def build_stage(x_left, x_right, rango_tex):
            ax = Axes(
                x_range=[x_left, x_right, np.pi / 2],
                y_range=[-2.5, 1.8, 1],
                x_length=11.1,
                y_length=5.0,
                axis_config={"include_tip": True},
                x_axis_config={"include_numbers": False},
                y_axis_config={"include_numbers": False},
            )
            ax.to_edge(DOWN, buff=0.45)

            axis_labels = ax.get_axis_labels(
                x_label=MathTex("x").scale(BASE_SCALE),
                y_label=MathTex("y").scale(BASE_SCALE),
            )

            curva = ax.plot(
                f,
                x_range=[x_left, x_right],
                color=BLUE_E,
                stroke_width=4,
                use_smoothing=True,
            )

            rango = MathTex(rango_tex).scale(BASE_SCALE).to_edge(RIGHT, buff=0.5).shift(UP * 2.4+LEFT)
            return VGroup(ax, axis_labels, curva, rango)

        stage_1 = build_stage(-2 * np.pi, 5 * np.pi / 2, r"x\in\left[-2\pi,\frac{5\pi}{2}\right]")
        stage_2 = build_stage(-4 * np.pi, 4 * np.pi, r"x\in\left[-4\pi,4\pi\right]")
        stage_3 = build_stage(-6 * np.pi, 6 * np.pi, r"x\in\left[-6\pi,6\pi\right]")
        stage_actual = stage_1.copy()

        # =========================================================
        # 3. TIMELINE
        # =========================================================
        timeline = [
            {"anims": [Write(titulo)], "run_time": 0.8},
            {"anims": [Write(subtitulo)], "run_time": 0.8, "wait": 0.2},
            {"anims": [FadeIn(stage_actual)], "run_time": 1.2},
            {"anims": [Transform(stage_actual, stage_2)], "run_time": 1.6, "wait": 0.8},
            {"anims": [Transform(stage_actual, stage_3)], "run_time": 1.6, "wait": 2.0},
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
        audio_path = repo_root / "audio" / "E4_4.mp3"
        labels_path = repo_root / "score" / "e4_4.txt"
        tl = Timeline(self, str(audio_path), str(labels_path))

        tl.play_between("duracion_total", Succession(*secuencia))
        tl.wait_until_end()


# Renderizar
# manim -pqm scenes/e4_4.py E4_4
