from manim import *
from pathlib import Path
try:
    from scenes.timeline import Timeline
except ModuleNotFoundError:
    from timeline import Timeline


class E3_6(Scene):
    def construct(self):
        BASE_SCALE = 0.5

        # =========================================================
        # 1. CABECERA
        # =========================================================
        titulo = Tex(r"Bosquejo de la curva \(f(x)=\frac{x^2-5x+4}{x^2}\)").scale(0.7)

        cabecera = VGroup(titulo).arrange(
            DOWN, aligned_edge=LEFT, buff=0.12
        )
        cabecera.to_edge(UP, buff=0.25).to_edge(LEFT, buff=0.6)

        # =========================================================
        # 2. EJES Y ASÍNTOTAS
        # =========================================================
        ax = Axes(
            x_range=[-8, 8, 1],
            y_range=[-2, 15, 1],
            x_length=10.2,
            y_length=5.4,
            axis_config={"include_tip": True},
            x_axis_config={"include_numbers": False},
            y_axis_config={"include_numbers": False},
        )
        ax.to_edge(DOWN, buff=0.55).scale(1).shift(UP)

        axis_labels = ax.get_axis_labels(
            x_label=MathTex("x").scale(BASE_SCALE),
            y_label=MathTex("y").scale(BASE_SCALE),
        )

        asintota_vertical = DashedLine(
            ax.c2p(0, -1.35),
            ax.c2p(0, 5.7),
            dash_length=0.08,
            color=GRAY_B,
            stroke_width=2.4,
        )
        asintota_horizontal = DashedLine(
            ax.c2p(-8, 1),
            ax.c2p(7, 1),
            dash_length=0.08,
            color=GRAY_B,
            stroke_width=2.4,
        )
        etiqueta_y1 = MathTex("y=1").scale(BASE_SCALE).next_to(
            ax.c2p(-2.3, 1), UP, buff=0.08
        )

        # =========================================================
        # 3. CURVA POR TRAMOS
        # =========================================================
        def f(x):
            return (x**2 - 5 * x + 4) / (x**2)

        rama_izq = ax.plot(
            f,
            x_range=[-8, -0.8],
            color=BLUE_E,
            use_smoothing=True,
            stroke_width=4,
        )
        rama_der = ax.plot(
            f,
            x_range=[0.4, 7.0],
            color=BLUE_E,
            use_smoothing=True,
            stroke_width=4,
        )

        # =========================================================
        # 4. PUNTOS Y GUÍAS CLAVE
        # =========================================================
        x_min = 8 / 5
        y_min = -9 / 16
        x_inf = 12 / 5
        y_inf = -7 / 18

        p0 = Circle(radius=0.045, color=WHITE, stroke_width=2.2).move_to(ax.c2p(0, 0))
        p1 = Dot(ax.c2p(1, 0), radius=0.045, color=YELLOW)
        p4 = Dot(ax.c2p(4, 0), radius=0.045, color=YELLOW)
        pmin = Dot(ax.c2p(x_min, y_min), radius=0.045, color=YELLOW)
        pinf = Dot(ax.c2p(x_inf, y_inf), radius=0.045, color=YELLOW)

        def tick_and_label(x_value, label):
            tick = Line(
                ax.c2p(x_value, 0) + UP * 0.07,
                ax.c2p(x_value, 0) + DOWN * 0.07,
                stroke_width=2,
            )
            txt = MathTex(label).scale(BASE_SCALE).next_to(tick, DOWN, buff=0.09)
            return VGroup(tick, txt)

        t1 = tick_and_label(1, "1")
        tmin = tick_and_label(x_min, r"\frac{8}{5}")
        tinf = tick_and_label(x_inf, r"\frac{12}{5}")
        t4 = tick_and_label(4, "4")

        g_min_h = DashedLine(
            ax.c2p(0, y_min),
            ax.c2p(x_min, y_min),
            dash_length=0.07,
            color=GRAY_B,
            stroke_width=2,
        )
        g_inf_h = DashedLine(
            ax.c2p(0, y_inf),
            ax.c2p(x_inf, y_inf),
            dash_length=0.07,
            color=GRAY_B,
            stroke_width=2,
        )
        g_min_v = DashedLine(
            ax.c2p(x_min, 0),
            ax.c2p(x_min, y_min),
            dash_length=0.07,
            color=GRAY_B,
            stroke_width=2,
        )
        g_inf_v = DashedLine(
            ax.c2p(x_inf, 0),
            ax.c2p(x_inf, y_inf),
            dash_length=0.07,
            color=GRAY_B,
            stroke_width=2,
        )

        y_min_label = MathTex(r"-\frac{9}{16}").scale(BASE_SCALE).next_to(
            ax.c2p(0, y_min), LEFT+DOWN*0.6, buff=0.1
        )
        y_inf_label = MathTex(r"-\frac{7}{18}").scale(BASE_SCALE).next_to(
            ax.c2p(0, y_inf), LEFT+UP*0.6, buff=0.1
        )

        # =========================================================
        # 5. TIMELINE
        # =========================================================
        timeline = [
            {"anims": [Write(titulo)], "run_time": 0.6},
            {"anims": [Create(ax), FadeIn(axis_labels)], "run_time": 1.0},
            {
                "anims": [Create(asintota_vertical), Create(asintota_horizontal), FadeIn(etiqueta_y1)],
                "run_time": 1.0,
            },
            {"anims": [Create(rama_izq)], "run_time": 1.5},
            {"anims": [Create(rama_der)], "run_time": 1.7},
            {"anims": [FadeIn(p0)], "run_time": 0.35},
            {"anims": [FadeIn(p1), FadeIn(p4)], "run_time": 0.55},
            {"anims": [FadeIn(t1), FadeIn(t4)], "run_time": 0.55},
            {"anims": [FadeIn(pmin), FadeIn(pinf)], "run_time": 0.55},
            {"anims": [FadeIn(tmin), FadeIn(tinf)], "run_time": 0.55},
            {"anims": [Create(g_min_v), Create(g_min_h), FadeIn(y_min_label)], "run_time": 0.8},
            {"anims": [Create(g_inf_v), Create(g_inf_h), FadeIn(y_inf_label)], "run_time": 0.8, "wait": 2.0},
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
        audio_path = repo_root / "audio" / "E3_6.mp3"
        labels_path = repo_root / "score" / "e3_6.txt"
        tl = Timeline(self, str(audio_path), str(labels_path))

        tl.play_between("duracion_total", Succession(*secuencia))
        tl.wait_until_end()


# Renderizar
# manim -pql scenes/e3_6.py E3_6

