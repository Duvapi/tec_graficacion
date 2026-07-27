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


class E3_1(Scene):
    def construct(self):
        BASE_SCALE = 0.7

        # =========================================================
        # 1. CABECERA
        # =========================================================
        titulo = Tex("Ejemplo 2").scale(BASE_SCALE)
        enunciado = Tex(
            r"Trazar la gráfica de la función definida por \(f(x)=\frac{x^2-5x+4}{x^2}\)"
        ).scale(BASE_SCALE)

        cabecera = VGroup(titulo, enunciado).arrange(
            DOWN, aligned_edge=LEFT, buff=0.16
        )

        # =========================================================
        # 2. COLUMNA IZQUIERDA (DOMINIO + INTERCEPTO Y)
        # =========================================================
        paso1 = Tex("1. Dominio").scale(BASE_SCALE)
        idea_dominio = Tex(
            r"El denominador no puede ser igual a \(0\)."
        ).scale(BASE_SCALE)
        condicion = MathTex(
            r"x^2\neq 0 \qquad \Rightarrow \qquad x\neq 0"
        ).scale(BASE_SCALE)
        dominio = MathTex(r"D_f=\mathbb{R} - \{0\}").scale(BASE_SCALE)

        paso2 = Tex("2. Interceptos").scale(BASE_SCALE)
        intercepto_y_texto = Tex(
            r"Con el eje \(y\): hacemos \(x=0\)."
        ).scale(BASE_SCALE)
        calc_y = MathTex(r"f(0)\text{ no existe}").scale(BASE_SCALE)
        no_y = MathTex(
            r"\Rightarrow \text{ no hay intercepto con el eje }y"
        ).scale(BASE_SCALE)

        col_izq = VGroup(
            paso1,
            idea_dominio,
            condicion,
            dominio,
            paso2,
            intercepto_y_texto,
            calc_y,
            no_y,
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.18)

        # =========================================================
        # 3. COLUMNA DERECHA (INTERCEPTOS EN X)
        # =========================================================
        intercepto_x_texto = Tex(
            r"Con el eje \(x\): resolvemos \(f(x)=0\)."
        ).scale(BASE_SCALE)

        eq1 = MathTex(r"\frac{x^2-5x+4}{x^2}=0").scale(BASE_SCALE)
        eq2 = MathTex(r"x\neq 0 \quad \text{y} \quad x^2-5x+4=0").scale(BASE_SCALE)
        eq3 = MathTex(r"(x-4)(x-1)=0").scale(BASE_SCALE)
        eq4 = MathTex(r"x=4 \qquad \text{o} \qquad x=1").scale(BASE_SCALE)
        puntos_x = MathTex(r"(4,0), \qquad (1,0)").scale(BASE_SCALE)
        puntos_x.set_color(YELLOW)

        col_der = VGroup(
            intercepto_x_texto,
            eq1,
            eq2,
            eq3,
            eq4,
            puntos_x,
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.16)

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
            header_height=1.6,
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
            {"anims": [FadeIn(idea_dominio)], "run_time": 0.6},
            {"anims": [Write(condicion)], "run_time": 0.8},
            {"anims": [Write(dominio)], "run_time": 0.8, "wait": 0.8},
            {"anims": [Write(paso2)], "run_time": 0.7},
            {"anims": [FadeIn(intercepto_y_texto)], "run_time": 0.6},
            {"anims": [Write(calc_y)], "run_time": 0.7},
            {"anims": [Write(no_y)], "run_time": 0.8, "wait": 0.8},
            {"anims": [FadeIn(intercepto_x_texto)], "run_time": 0.6},
            {"anims": [Write(eq1)], "run_time": 0.7},
            {"anims": [Write(eq2)], "run_time": 0.8},
            {"anims": [Write(eq3)], "run_time": 0.7},
            {"anims": [Write(eq4)], "run_time": 0.8},
            {"anims": [FadeIn(puntos_x)], "run_time": 0.7, "wait": 2.0},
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
        audio_path = repo_root / "audio" / "E3_1.mp3"
        labels_path = repo_root / "score" / "e3_1.txt"
        tl = Timeline(self, str(audio_path), str(labels_path))

        tl.play_between("duracion_total", Succession(*secuencia))
        tl.wait_until_end()


# Renderizar
# manim -pqm scenes/e3_1.py E3_1

