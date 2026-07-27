from manim import *
from pathlib import Path
try:
    from scenes.layout_helpers import apply_two_column_layout
except ModuleNotFoundError:
    from layout_helpers import apply_two_column_layout
try:
    from scenes.timeline import Timeline
except ModuleNotFoundError:
    from timeline import Timeline


class E3_5(Scene):
    def construct(self):
        BASE_SCALE = 0.7

        # =========================================================
        # 1. CABECERA (RESUMEN EJEMPLO 2, p. 5)
        # =========================================================
        titulo = Tex("Resumen del ejemplo 2").scale(BASE_SCALE)
        funcion = MathTex(
            r"f(x)=\frac{x^2-5x+4}{x^2}"
        ).scale(BASE_SCALE)

        cabecera = VGroup(titulo, funcion).arrange(
            DOWN, aligned_edge=LEFT, buff=0.16
        )

        # =========================================================
        # 2. COLUMNA IZQUIERDA
        # =========================================================
        b1 = Tex("1) Dominio").scale(BASE_SCALE)
        b1c = MathTex(r"D_f=\mathbb{R} - \{0\}").scale(BASE_SCALE)

        b2 = Tex("2) Interceptos").scale(BASE_SCALE)
        b2c = MathTex(r"(1,0),\ (4,0)").scale(BASE_SCALE)

        b3 = Tex("3) Asíntotas").scale(BASE_SCALE)
        b3c1 = MathTex(
            r"x=0",
            r"y=1").scale(BASE_SCALE)

        b4 = Tex("4) Crecimiento - decrecimiento").scale(BASE_SCALE)
        b4c1 = MathTex(
            r"f\ \text{crece en}\ (-\infty,0)\ \text{y}\ \left(\frac{8}{5},\infty\right)"
        ).scale(BASE_SCALE)
        b4c2 = MathTex(
            r"f\ \text{decrece en}\ \left(0,\frac{8}{5}\right)"
        ).scale(BASE_SCALE)

        col_izq = VGroup(
            b1, b1c,
            b2, b2c,
            b3, b3c1,
            b4, b4c1, b4c2,
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.14)

        # =========================================================
        # 3. COLUMNA DERECHA
        # =========================================================
        b5 = Tex("5) Extremos locales").scale(BASE_SCALE)
        b5c1 = MathTex(
            r"\text{Mínimo local en }x=\frac{8}{5}"
        ).scale(BASE_SCALE)
        b5c2 = MathTex(
            r"f\!\left(\frac{8}{5}\right)=-\frac{9}{16}\approx -0.5625"
        ).scale(BASE_SCALE)

        b6 = Tex("6) Concavidad y puntos de inflexión").scale(BASE_SCALE)
        b6c1 = MathTex(
            r"f\ \text{cóncava arriba en }(-\infty,0)\ \text{y}\ \left(0,\frac{12}{5}\right)"
        ).scale(BASE_SCALE)
        b6c2 = MathTex(
            r"f\ \text{cóncava abajo en }\left(\frac{12}{5},\infty\right)"
        ).scale(BASE_SCALE)
        b6c3 = MathTex(
            r"\text{En }x=\frac{12}{5}\ \text{hay inflexión,}\ \\"
            r"f\!\left(\frac{12}{5}\right)=-\frac{7}{18}\approx -0.3889"
        ).scale(BASE_SCALE)

        col_der = VGroup(
            b5, b5c1, b5c2,
            b6, b6c1, b6c2, b6c3,
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.14)

        # =========================================================
        # 4. LAYOUT GENERAL (RETÍCULA FIJA)
        # =========================================================
        apply_two_column_layout(
            cabecera,
            col_izq,
            col_der,
            margin_x=0.8,
            margin_top=0.2,
            margin_bottom=0.2,
            header_height=1.5,
            header_body_gap=0.25,
            col_gap=0.9,
        )

        # =========================================================
        # 5. TIMELINE
        # =========================================================
        timeline = [
            {"anims": [Write(titulo)], "run_time": 0.9},
            {"anims": [Write(funcion)], "run_time": 0.9},
            {"anims": [FadeIn(b1)], "run_time": 0.5},
            {"anims": [Write(b1c)], "run_time": 0.6},
            {"anims": [FadeIn(b2)], "run_time": 0.5},
            {"anims": [Write(b2c)], "run_time": 0.6},
            {"anims": [FadeIn(b3)], "run_time": 0.5},
            {"anims": [Write(b3c1)], "run_time": 0.5},
            {"anims": [FadeIn(b4)], "run_time": 0.5},
            {"anims": [Write(b4c1)], "run_time": 0.7},
            {"anims": [Write(b4c2)], "run_time": 0.7, "wait": 0.5},
            {"anims": [FadeIn(b5)], "run_time": 0.5},
            {"anims": [Write(b5c1)], "run_time": 0.7},
            {"anims": [Write(b5c2)], "run_time": 0.7},
            {"anims": [FadeIn(b6)], "run_time": 0.5},
            {"anims": [Write(b6c1)], "run_time": 0.7},
            {"anims": [Write(b6c2)], "run_time": 0.7},
            {"anims": [Write(b6c3)], "run_time": 0.8, "wait": 2.0},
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
        audio_path = repo_root / "audio" / "E3_5.mp3"
        labels_path = repo_root / "score" / "e3_5.txt"
        tl = Timeline(self, str(audio_path), str(labels_path))

        tl.play_between("duracion_total", Succession(*secuencia))
        tl.wait_until_end()


# Renderizar
# manim -pqm scenes/e3_5.py E3_5

