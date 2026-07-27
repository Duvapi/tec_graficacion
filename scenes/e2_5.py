from manim import *
from pathlib import Path
try:
    from scenes.timeline import Timeline
except ModuleNotFoundError:
    from timeline import Timeline


class E2_5(Scene):
    def construct(self):
        BASE_SCALE = 0.7

        # =========================================================
        # 1. CABECERA
        # =========================================================
        titulo = Tex(
            r"Esbozo de la gráfica ",
            r"\(f(x)=\frac{x^3}{3}-\frac{3x^2}{2}\)", color=YELLOW
        ).scale(BASE_SCALE)
        titulo.to_edge(UL, buff=0.5)

        # =========================================================
        # 2. EJES Y CURVA
        # =========================================================
        ax = Axes(
            x_range=[-1, 5.5, 1],
            y_range=[-6, 5, 1],
            x_length=8.2,
            y_length=4.8,
            axis_config={"include_tip": True},
        )
        ax.to_edge(DOWN, buff=0.6)

        labels = ax.get_axis_labels(
            x_label=MathTex("x").scale(BASE_SCALE + 0.05),
            y_label=MathTex("y").scale(BASE_SCALE + 0.05),
        )

        def f(x):
            return x**3 / 3 - 3 * x**2 / 2

        curva = ax.plot(
            f,
            x_range=[-0.8, 5.0],
            use_smoothing=True,
        )

        # =========================================================
        # 3. PUNTOS IMPORTANTES
        # =========================================================
        dot_origen = Dot(ax.c2p(0, 0), radius=0.06, color=YELLOW)
        dot_intercepto = Dot(ax.c2p(4.5, 0), radius=0.06, color=YELLOW)
        dot_min = Dot(ax.c2p(3, -4.5), radius=0.06, color=YELLOW)
        dot_inf = Dot(ax.c2p(1.5, -2.25), radius=0.06, color=YELLOW)

        etiqueta_origen = MathTex(r"(0,0)").scale(BASE_SCALE - 0.05)
        etiqueta_intercepto = MathTex(r"\left(\frac{9}{2},0\right)").scale(BASE_SCALE - 0.05)
        etiqueta_min = MathTex(r"\left(3,-\frac{9}{2}\right)").scale(BASE_SCALE - 0.05)
        etiqueta_inf = MathTex(r"\left(\frac{3}{2},-\frac{9}{4}\right)").scale(BASE_SCALE - 0.05)

        etiqueta_origen.next_to(dot_origen, UP + RIGHT, buff=0.12)
        etiqueta_intercepto.next_to(dot_intercepto, UP + LEFT * 0.5, buff=0.12)
        etiqueta_min.next_to(dot_min, DOWN, buff=0.12)
        etiqueta_inf.next_to(dot_inf, LEFT, buff=0.12)

        # =========================================================
        # 4. ÉNFASIS VISUAL
        # =========================================================
        guia_max = Tex("máximo local").scale(BASE_SCALE - 0.25)
        guia_min = Tex("mínimo local").scale(BASE_SCALE - 0.25)
        guia_inf = Tex("inflexión").scale(BASE_SCALE - 0.25)

        guia_max.next_to(dot_origen, LEFT + UP, buff=0.2)
        guia_min.next_to(dot_min, RIGHT, buff=0.3)
        guia_inf.next_to(dot_inf, UP + RIGHT, buff=0.12)

        # =========================================================
        # 5. TIMELINE
        # =========================================================
        timeline = [
            {"anims": [Write(titulo)], "run_time": 0.9, "wait": 0.4},
            {"anims": [Create(ax), FadeIn(labels)], "run_time": 0.9, "wait": 0.4},
            {"anims": [Create(curva)], "run_time": 2.5, "wait": 0.8},
            {
                "anims": [
                    FadeIn(dot_origen),
                    FadeIn(dot_intercepto),
                    FadeIn(etiqueta_origen),
                    FadeIn(etiqueta_intercepto),
                ],
                "run_time": 1.4,
                "wait": 0.8,
            },
            {"anims": [FadeIn(dot_min), FadeIn(etiqueta_min)], "run_time": 1.0, "wait": 0.8},
            {"anims": [FadeIn(dot_inf), FadeIn(etiqueta_inf)], "run_time": 1.0, "wait": 1.0},
            {"anims": [FadeIn(guia_max), FadeIn(guia_min), FadeIn(guia_inf)], "run_time": 1.0, "wait": 2.0},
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
        audio_path = repo_root / "audio" / "E2-5.mp3"
        labels_path = repo_root / "score" / "e2_5.txt"
        tl = Timeline(self, str(audio_path), str(labels_path))

        tl.play_between("duracion_total", Succession(*secuencia))
        tl.wait_until_end()


# Renderizar
# manim -pqm scenes/e2_5.py E2_5

