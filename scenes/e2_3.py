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


class E2_3(Scene):
    def construct(self):
        BASE_SCALE = 0.7

        # =========================================================
        # 1. CABECERA
        # =========================================================
        recordatorio = MathTex(
            r"f(x)=\frac{x^3}{3}-\frac{3x^2}{2}, \qquad f'(x)=x^2-3x"
        ).scale(BASE_SCALE)
        cabecera = VGroup(recordatorio).arrange(
            DOWN, aligned_edge=LEFT, buff=0.18
        )

        # =========================================================
        # 2. COLUMNA IZQUIERDA (CONCAVIDAD)
        # =========================================================
        paso6 = Tex("6. Concavidad").scale(BASE_SCALE)
        segunda = MathTex(r"f''(x)=2x-3").scale(BASE_SCALE)
        texto_cero = Tex(r"¿Dónde \(f''(x)=0\) ó \(f''(x)\) no existe?").scale(BASE_SCALE)

        eq1 = MathTex(r"2x-3=0").scale(BASE_SCALE)
        eq2 = MathTex(r"x=\frac{3}{2}").scale(BASE_SCALE)
        desarrollo = VGroup(eq1, eq2).arrange(DOWN, aligned_edge=LEFT, buff=0.14)

        recta = NumberLine(
            x_range=[-1, 4, 1],
            length=4.8,
            include_numbers=False,
            include_tip=False,
        )
        punto = Dot(recta.n2p(1.5), radius=0.045)
        etiqueta = MathTex(r"\frac{3}{2}").scale(BASE_SCALE)
        signo_izq = MathTex("------", color=ORANGE).scale(BASE_SCALE)
        signo_der = MathTex("++++++", color=ORANGE).scale(BASE_SCALE)
        texto_signo = Tex(r"Signo de \(f''(x)\)").scale(BASE_SCALE)

        etiqueta.next_to(recta.n2p(1.5), DOWN, buff=0.1)
        signo_izq.move_to(recta.n2p(0.4) + UP * 0.35)
        signo_der.move_to(recta.n2p(2.8) + UP * 0.35)
        texto_signo.next_to(recta, UP, buff=0.35)

        bloque_recta = VGroup(
            texto_signo,
            recta,
            punto,
            etiqueta,
            signo_izq,
            signo_der,
        )

        conc_abajo = MathTex(
            r"f \text{ cóncava hacia abajo en }(-\infty,\tfrac{3}{2})", color=YELLOW
        ).scale(BASE_SCALE)
        conc_arriba = MathTex(
            r"f \text{ cóncava hacia arriba en }(\tfrac{3}{2},\infty)", color=YELLOW
        ).scale(BASE_SCALE)

        col_izq = VGroup(
            paso6,
            segunda,
            texto_cero,
            desarrollo,
            bloque_recta,
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.2)

        # =========================================================
        # 3. COLUMNA DERECHA (PUNTO DE INFLEXIÓN)
        # =========================================================
        texto_inflexion = Tex(
            r"Como la concavidad cambia en \(x=\frac{3}{2}\), \\"
            r" hay punto de inflexión."
        ).scale(BASE_SCALE)

        valor_y = MathTex(
            r"f\left(\frac{3}{2}\right)"
            r"=\frac{\left(\frac{3}{2}\right)^3}{3}-\frac{3\left(\frac{3}{2}\right)^2}{2}= \cdots =-\frac{9}{4}"
        ).scale(BASE_SCALE)

        punto_inflexion = Tex(
            r"\(\left(\frac{3}{2},-\frac{9}{4}\right)\) ",
            r"es punto de inflexión", color=YELLOW
        ).scale(BASE_SCALE)

        col_der = VGroup(
            conc_abajo,
            conc_arriba,
            texto_inflexion,
            valor_y,
            punto_inflexion
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.2)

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
            {"anims": [Write(recordatorio)], "run_time": 1.0, "wait": 0.4},
            {"anims": [Write(paso6)], "run_time": 0.9},
            {"anims": [Write(segunda)], "run_time": 0.8, "wait": 0.5},
            {"anims": [FadeIn(texto_cero)], "run_time": 0.6},
            {"anims": [Write(eq1)], "run_time": 0.7},
            {"anims": [Write(eq2)], "run_time": 0.7, "wait": 0.7},
            {"anims": [FadeIn(texto_signo)], "run_time": 0.6},
            {"anims": [Create(recta), FadeIn(punto), FadeIn(etiqueta)], "run_time": 0.9},
            {"anims": [FadeIn(signo_izq)], "run_time": 0.5},
            {"anims": [FadeIn(signo_der)], "run_time": 0.5, "wait": 0.8},
            {"anims": [Write(conc_abajo)], "run_time": 0.9},
            {"anims": [Write(conc_arriba)], "run_time": 0.9, "wait": 1.0},
            {"anims": [FadeIn(texto_inflexion)], "run_time": 0.7},
            {"anims": [Write(valor_y)], "run_time": 0.9},
            {"anims": [FadeIn(punto_inflexion)], "run_time": 0.7, "wait": 1.0}
        ]

        def build_block(steps):
            seq = []
            for step in steps:
                if step.get("anims"):
                    seq.append(
                        AnimationGroup(
                            *step["anims"],
                            lag_ratio=0.0,
                            run_time=step.get("run_time", 1.0),
                        )
                    )
                if "wait" in step and step["wait"] > 0:
                    seq.append(Wait(step["wait"]))
            return Succession(*seq)

        bloque_recordatorio = build_block(timeline[0:1])
        bloque_hasta_eq2 = build_block(timeline[1:6])
        bloque_hasta_signo_der = build_block(timeline[6:10])
        bloque_hasta_conc_arriba = build_block(timeline[10:12])
        bloque_hasta_punto_inflexion = build_block(timeline[12:15])

        repo_root = Path(__file__).resolve().parents[1]
        audio_path = repo_root / "audio" / "E2-3.mp3"
        labels_path = repo_root / "score" / "e2_3.txt"
        tl = Timeline(self, str(audio_path), str(labels_path))

        tl.play_between("recordatorio", bloque_recordatorio)
        tl.play_between("hasta_eq2", bloque_hasta_eq2)
        tl.play_between("hasta_signo_der", bloque_hasta_signo_der)
        tl.play_between("hasta_conc_arriba", bloque_hasta_conc_arriba)
        tl.play_between("hasta_punto_inflexion", bloque_hasta_punto_inflexion)
        tl.wait_until_end()


# Renderizar
# manim -pqm scenes/e2_3.py E2_3

