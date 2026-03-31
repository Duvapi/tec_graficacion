from manim import *
import numpy as np
from pathlib import Path
try:
    from scenes.timeline import Timeline
except ModuleNotFoundError:
    from timeline import Timeline


class E4_3(Scene):
    def construct(self):
        BASE_SCALE = 0.7

        # =========================================================
        # 1. CABECERA Y DESARROLLO
        # =========================================================
        titulo = Tex("Ejercicio propuesto 3", color=YELLOW).scale(BASE_SCALE + 0.08).shift(DOWN*0.5)
        enunciado_1 = Tex(
            r"Esboce la gráfica de $f(x)=\sin x+\cos(2x)$ para $0\leq x\leq 2\pi$."
        ).scale(BASE_SCALE)

        derivada_1 = MathTex(
            r"f'(x)=\cos x-2\sin(2x)"
        ).scale(BASE_SCALE)
        derivada_2 = MathTex(
            r"f''(x)=-\sin x-4\cos(2x)"
        ).scale(BASE_SCALE)

        rec = Dot(radius=0.5, fill_opacity=0, stroke_opacity=0)
        id_1 = MathTex(r"\sin(2x)=2\sin x\cos x").scale(BASE_SCALE - 0.02)
        id_2 = MathTex(r"\cos(2x)=\cos^2x-\sin^2x").scale(BASE_SCALE - 0.02)
        id_3 = MathTex(r"\cos^2x=1-\sin^2x").scale(BASE_SCALE - 0.02)
        id_4 = MathTex(r"\sin^2x=1-\cos^2x").scale(BASE_SCALE - 0.02)

        bloque_izq = VGroup(
            titulo,
            enunciado_1,
            derivada_1,
            derivada_2,
            rec,
            id_1,
            id_2,
            id_3,
            id_4,
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.2)
        bloque_izq.to_edge(LEFT, buff=0.4).to_edge(UP, buff=0.2)

        # =========================================================
        # 2. EJE Y CURVA EN [0, 2PI]
        # =========================================================
        ax = Axes(
            x_range=[0, 2 * np.pi + 0.2, np.pi / 2],
            y_range=[-3, 3, 1],
            x_length=6.4,
            y_length=4.6,
            axis_config={"include_tip": True},
            x_axis_config={"include_numbers": False},
            y_axis_config={"include_numbers": False},
        )
        ax.to_edge(DOWN, buff=0.55).shift(RIGHT*1.5).scale(1.1)

        axis_labels = ax.get_axis_labels(
            x_label=MathTex("x").scale(BASE_SCALE),
            y_label=MathTex("y").scale(BASE_SCALE),
        )

        def f(x):
            return np.sin(x) + np.cos(2 * x)

        curva = ax.plot(
            f,
            x_range=[0, 2 * np.pi],
            color=BLUE_E,
            stroke_width=4,
            use_smoothing=True,
        )

        t_pi2 = MathTex(r"\frac{\pi}{2}").scale(BASE_SCALE).next_to(ax.c2p(np.pi / 2, 0), DOWN, buff=0.1)
        t_3pi2 = MathTex(r"\frac{3\pi}{2}").scale(BASE_SCALE).next_to(ax.c2p(3 * np.pi / 2, 0), DOWN, buff=0.1)
        t_2pi = MathTex(r"2\pi").scale(BASE_SCALE).next_to(ax.c2p(2 * np.pi, 0), DOWN, buff=0.1)

        p_pi2 = Dot(ax.c2p(np.pi / 2, f(np.pi / 2)), radius=0.05, color=YELLOW)
        p_3pi2 = Dot(ax.c2p(3 * np.pi / 2, f(3 * np.pi / 2)), radius=0.05, color=YELLOW)
        p_2pi = Dot(ax.c2p(2 * np.pi, f(2 * np.pi)), radius=0.05, color=YELLOW)

        # =========================================================
        # 3. TIMELINE
        # =========================================================
        timeline = [
            {"anims": [Write(titulo)], "run_time": 0.8},
            {"anims": [Write(enunciado_1)], "run_time": 0.9},
            {"anims": [Write(derivada_1)], "run_time": 0.8},
            {"anims": [Write(derivada_2)], "run_time": 0.8},
            {"anims": [FadeIn(rec), FadeIn(id_1), FadeIn(id_2), FadeIn(id_3), FadeIn(id_4)], "run_time": 1.0, "wait": 0.2},
            {"anims": [Create(ax), FadeIn(axis_labels)], "run_time": 1.0},
            {"anims": [Create(curva)], "run_time": 1.8},
            {"anims": [FadeIn(t_pi2), FadeIn(t_3pi2), FadeIn(t_2pi)], "run_time": 0.7},
            {"anims": [FadeIn(p_pi2), FadeIn(p_3pi2), FadeIn(p_2pi)], "run_time": 0.7, "wait": 1.8},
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
        audio_path = repo_root / "audio" / "E4_3.mp3"
        labels_path = repo_root / "score" / "e4_3.txt"
        tl = Timeline(self, str(audio_path), str(labels_path))

        tl.play_between("duracion_total", Succession(*secuencia))
        tl.wait_until_end()


# Renderizar
# manim -pql scenes/e4_3.py E4_3
