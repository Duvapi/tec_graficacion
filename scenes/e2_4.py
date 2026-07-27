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


class E2_4(Scene):
    def construct(self):
        BASE_SCALE = 0.7

        # =========================================================
        # 1. CABECERA
        # =========================================================
        titulo = Tex(r"Resumen del ejemplo 1").scale(BASE_SCALE)
        titulo[0].set_color(YELLOW)
        cabecera = VGroup(titulo).arrange(
            DOWN, aligned_edge=LEFT, buff=0.18
        )

        # =========================================================
        # 2. BLOQUES DE RESUMEN
        # =========================================================
        bloque1_titulo = Tex("Dominio").scale(BASE_SCALE)
        bloque1_cont = MathTex(r"D_f=\mathbb{R}").scale(BASE_SCALE)

        bloque2_titulo = Tex("Interceptos").scale(BASE_SCALE)
        bloque2_cont = MathTex(
            r"(0,0), \qquad \left(\frac{9}{2},0\right)"
        ).scale(BASE_SCALE)

        bloque3_titulo = Tex("Asíntotas").scale(BASE_SCALE)
        bloque3_cont = MathTex(r"\text{No hay asíntotas}").scale(BASE_SCALE)

        bloque4_titulo = Tex("Crecimiento y decrecimiento").scale(BASE_SCALE)
        bloque4_cont1 = MathTex(
            r"f \text{ crece en }(-\infty,0) \text{ y } (3,\infty)"
        ).scale(BASE_SCALE)
        bloque4_cont2 = MathTex(
            r"f \text{ decrece en }(0,3)"
        ).scale(BASE_SCALE)

        bloque5_titulo = Tex("Extremos locales").scale(BASE_SCALE)
        bloque5_cont1 = MathTex(
            r"\text{Máximo local en }(0,0)"
        ).scale(BASE_SCALE)
        bloque5_cont2 = MathTex(
            r"\text{Mínimo local en }\left(3,-\frac{9}{2}\right)"
        ).scale(BASE_SCALE)

        bloque6_titulo = Tex("Concavidad y punto de inflexión").scale(BASE_SCALE)
        bloque6_cont1 = MathTex(
            r"f \text{ cóncava hacia abajo en }(-\infty,\tfrac{3}{2})"
        ).scale(BASE_SCALE)
        bloque6_cont2 = MathTex(
            r"f \text{ cóncava hacia arriba en }(\tfrac{3}{2},\infty)"
        ).scale(BASE_SCALE)
        bloque6_cont3 = MathTex(
            r"\text{Punto de inflexión en }\left(\tfrac{3}{2},-\tfrac{9}{4}\right)"
        ).scale(BASE_SCALE)

        bloque1 = VGroup(bloque1_titulo, bloque1_cont).arrange(
            DOWN, aligned_edge=LEFT, buff=0.11
        )
        bloque2 = VGroup(bloque2_titulo, bloque2_cont).arrange(
            DOWN, aligned_edge=LEFT, buff=0.11
        )
        bloque3 = VGroup(bloque3_titulo, bloque3_cont).arrange(
            DOWN, aligned_edge=LEFT, buff=0.11
        )
        bloque4 = VGroup(
            bloque4_titulo, bloque4_cont1, bloque4_cont2
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.09)
        bloque5 = VGroup(
            bloque5_titulo, bloque5_cont1, bloque5_cont2
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.09)
        bloque6 = VGroup(
            bloque6_titulo, bloque6_cont1, bloque6_cont2, bloque6_cont3
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.09)

        columna_izq = VGroup(bloque1, bloque2, bloque3, bloque4).arrange(
            DOWN, aligned_edge=LEFT, buff=0.32
        )
        columna_der = VGroup(bloque5, bloque6).arrange(
            DOWN, aligned_edge=LEFT, buff=0.28
        )

        # =========================================================
        # 3. LAYOUT GENERAL (RETÍCULA FIJA)
        # =========================================================
        apply_two_column_layout(
            cabecera,
            columna_izq,
            columna_der,
            margin_x=0.8,
            margin_top=0.5,
            margin_bottom=0.2,
            header_height=1.5,
            header_body_gap=0.25,
            col_gap=0.8,
        )

        # =========================================================
        # 4. TIMELINE (ORDEN CONSERVADO)
        # =========================================================
        timeline = [
            {"anims": [Write(titulo)], "run_time": 0.9},
            {"anims": [FadeIn(bloque1, shift=UP * 0.15)], "run_time": 0.6, "wait": 0.2},
            {"anims": [FadeIn(bloque2, shift=UP * 0.15)], "run_time": 0.6, "wait": 0.2},
            {"anims": [FadeIn(bloque3, shift=UP * 0.15)], "run_time": 0.6, "wait": 0.2},
            {"anims": [FadeIn(bloque4, shift=UP * 0.15)], "run_time": 0.7, "wait": 0.2},
            {"anims": [FadeIn(bloque5, shift=UP * 0.15)], "run_time": 0.7, "wait": 0.2},
            {"anims": [FadeIn(bloque6, shift=UP * 0.15)], "run_time": 0.8, "wait": 0.6},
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
        audio_path = repo_root / "audio" / "E2-4.mp3"
        labels_path = repo_root / "score" / "e2_4.txt"
        tl = Timeline(self, str(audio_path), str(labels_path))

        tl.play_between("duracion_total", Succession(*secuencia))
        tl.wait_until_end()


# Renderizar
# manim -pqm scenes/e2_4.py E2_4

