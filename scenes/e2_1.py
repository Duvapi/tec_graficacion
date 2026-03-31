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


class E2_1(Scene):
    def construct(self):
        BASE_SCALE = 0.7

        # =========================================================
        # 1. CABECERA
        # =========================================================
        titulo = Tex("Ejemplo 1", color=YELLOW).scale(BASE_SCALE)
        enunciado = Tex(
            r"Trazar la gráfica de la curva definida por \(f(x)=\frac{x^3}{3}-\frac{3x^2}{2}\)."
        ).scale(BASE_SCALE)

        cabecera = VGroup(titulo, enunciado).arrange(
            DOWN, aligned_edge=LEFT, buff=0.16
        )

        # =========================================================
        # 2. COLUMNA IZQUIERDA (DOMINIO + INTERCEPTO EN Y)
        # =========================================================
        paso1 = Tex("1. Dominio").scale(BASE_SCALE)
        idea_dominio = Tex(
            r"Como \(f\) es un polinomio, \\ su dominio es ",
            r"\(D_f=\mathbb{R}\)",
            r"."
        ).scale(BASE_SCALE)
        idea_dominio[1].set_color(YELLOW)

        paso2 = Tex("2. Interceptos").scale(BASE_SCALE)
        intercepto_y_texto = Tex(
            r"Con el eje \(y\), hacemos \(x=0\)."
        ).scale(BASE_SCALE)
        calc_y = MathTex(
            r"f(0)=\frac{0^3}{3}-\frac{3(0)^2}{2}=0 \rightarrow",
            r"(0,0)"
        ).scale(BASE_SCALE)
        calc_y[1].set_color(YELLOW)
        intercepto_x_texto = Tex(
            r"Con el eje \(x\), resolvemos \(f(x)=0\)."
        ).scale(BASE_SCALE)
        eq1 = MathTex(
            r"\frac{x^3}{3}-\frac{3x^2}{2}=0"
        ).scale(BASE_SCALE)

        col_izq = VGroup(
            paso1,
            idea_dominio,
            paso2,
            intercepto_y_texto,
            calc_y,
            intercepto_x_texto,
            eq1
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.18)

        # =========================================================
        # 3. COLUMNA DERECHA (INTERCEPTO EN X + ASÍNTOTAS)
        # =========================================================
        eq2 = MathTex(
            r"x^2\left(\frac{x}{3}-\frac{3}{2}\right)=0"
        ).scale(BASE_SCALE)
        eq3 = MathTex(
            r"x=0 \qquad \text{o} \qquad x=\frac{9}{2}"
        ).scale(BASE_SCALE)
        puntos_x = MathTex(
            r"(0,0)",
            r", \qquad",
            r"\left(\frac{9}{2},0\right)"
        ).scale(BASE_SCALE)
        puntos_x[0].set_color(YELLOW)
        puntos_x[2].set_color(YELLOW)

        paso3 = Tex("3. Asíntotas").scale(BASE_SCALE)
        idea_asintotas = Tex(
            r"Como \(f\) es un polinomio, \\",
            r"no tiene asíntotas."
        ).scale(BASE_SCALE)
        idea_asintotas[1].set_color(YELLOW)

        col_der = VGroup(
            eq2,
            eq3,
            puntos_x,
            paso3,
            idea_asintotas,
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.16)

        # =========================================================
        # 4. LAYOUT GENERAL (RETÍCULA FIJA)
        # =========================================================
        apply_two_column_layout(
            cabecera,
            col_izq,
            col_der,
            margin_x=0.8,
            margin_top=0.5,
            margin_bottom=0.2,
            header_height=1.5,
            header_body_gap=0.25,
            col_gap=0.9,
        )

        # =========================================================
        # 5. TIMELINE (ORDEN CONSERVADO)
        # =========================================================
        timeline = [
            {"anims": [Write(titulo)], "run_time": 0.9},
            {"anims": [FadeIn(enunciado)], "run_time": 0.6},
            {"anims": [Write(paso1)], "run_time": 0.7},
            {"anims": [FadeIn(idea_dominio)], "run_time": 0.7, "wait": 0.8},
            {"anims": [Write(paso2)], "run_time": 0.7},
            {"anims": [FadeIn(intercepto_y_texto)], "run_time": 0.6},
            {"anims": [Write(calc_y)], "run_time": 0.8, "wait": 0.8},
            {"anims": [FadeIn(intercepto_x_texto)], "run_time": 0.6},
            {"anims": [Write(eq1)], "run_time": 0.7},
            {"anims": [Write(eq2)], "run_time": 0.7},
            {"anims": [Write(eq3)], "run_time": 0.7},
            {"anims": [FadeIn(puntos_x)], "run_time": 0.7, "wait": 1.0},
            {"anims": [Write(paso3)], "run_time": 0.7},
            {"anims": [FadeIn(idea_asintotas)], "run_time": 0.7, "wait": 2.0},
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
        audio_path = repo_root / "audio" / "E2-1.mp3"
        labels_path = repo_root / "score" / "e2_1.txt"
        tl = Timeline(self, str(audio_path), str(labels_path))

        tl.play_between("duracion_total", Succession(*secuencia))
        tl.wait_until_end()


# Renderizar
# manim -pql scenes/e2_1.py E2_1

