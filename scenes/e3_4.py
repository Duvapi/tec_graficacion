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


class E3_4(Scene):
    def construct(self):
        BASE_SCALE = 0.7

        # =========================================================
        # 1. CABECERA
        # =========================================================
        #titulo = Tex("Ejemplo 2").scale(BASE_SCALE)
        recordatorio = MathTex(
            r"f(x)=\frac{x^2-5x+4}{x^2}, \qquad f'(x)=\frac{5}{x^2}-\frac{8}{x^3}"
        ).scale(BASE_SCALE)
        paso6 = Tex("6. Concavidad").scale(BASE_SCALE)

        cabecera = VGroup(recordatorio, paso6).arrange(
            DOWN, aligned_edge=LEFT, buff=0.16
        )

        # =========================================================
        # 2. COLUMNA IZQUIERDA (CONCAVIDAD)
        # =========================================================
        segunda1 = MathTex(
            r"f''(x)=-\frac{10}{x^3}+\frac{24}{x^4}"
        ).scale(BASE_SCALE)
        segunda2 = MathTex(
            r"f''(x)=\frac{-10x+24}{x^4}"
        ).scale(BASE_SCALE)

        texto_cero = Tex(
            r"¿Dónde \(f''(x)=0\) ó \(f''(x)\) no existe?"
        ).scale(BASE_SCALE)
        eq1 = MathTex(r"\frac{-10x+24}{x^4}=0 \quad \text{ ó } \quad x^4=0").scale(BASE_SCALE)
        eq2 = MathTex(r"-10x+24=0 \quad \text{ ó } \quad x^4=0").scale(BASE_SCALE)
        eq3 = MathTex(r"x=\frac{12}{5}\quad \text{ó} \quad  x=0").scale(BASE_SCALE)

        recta = NumberLine(
            x_range=[-3, 4, 1],
            length=4.8,
            include_numbers=False,
            include_tip=False,
        )
        p0 = Dot(recta.n2p(0), radius=0.05)
        pcrit = Dot(recta.n2p(2.4), radius=0.05)

        et0 = MathTex("0").scale(BASE_SCALE)
        etcrit = MathTex(r"\frac{12}{5}").scale(BASE_SCALE)
        et0.next_to(p0, DOWN, buff=0.1)
        etcrit.next_to(pcrit, DOWN, buff=0.1)

        signo_izq = MathTex("+++++", color=ORANGE).scale(BASE_SCALE)
        signo_mid = MathTex("+++++", color=ORANGE).scale(BASE_SCALE)
        signo_der = MathTex("-----", color=ORANGE).scale(BASE_SCALE)
        signo_izq.move_to(recta.n2p(-1.5) + UP * 0.35)
        signo_mid.move_to(recta.n2p(1.2) + UP * 0.35)
        signo_der.move_to(recta.n2p(3.2) + UP * 0.35)

        texto_signo = Tex(r"Signo de \(f''(x)\)").scale(BASE_SCALE)
        texto_signo.next_to(recta, UP, buff=0.35)


        bloque_recta = VGroup(
            texto_signo,
            recta,
            p0,
            pcrit,
            et0,
            etcrit,
            signo_izq,
            signo_mid,
            signo_der
        )

        conc1 = Tex(
            r"\(f\) es cóncava hacia arriba en los intervalos \\ \((-\infty,0)\) y \(\left(0,\frac{12}{5}\right)\)", color=YELLOW
        ).scale(BASE_SCALE)
        conc3 = MathTex(
            r"f \text{ es cóncava hacia abajo en }\left(\frac{12}{5},\infty\right)", color=YELLOW
        ).scale(BASE_SCALE)

        col_izq = VGroup(
            segunda1,
            segunda2,
            texto_cero,
            eq1,
            eq2,
            eq3
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.15)

        # =========================================================
        # 3. COLUMNA DERECHA (PUNTO DE INFLEXIÓN)
        # =========================================================
        texto_inflexion = Tex(
            r"En \(x=\frac{12}{5}\), hay punto de inflexión, \\ y es \(\left(\frac{12}{5}, -\frac{7}{18}\right)\).",
            color=YELLOW,
        ).scale(BASE_SCALE)

        col_der = VGroup(
            bloque_recta,
            conc1,
            conc3,
            texto_inflexion
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.15)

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
            {"anims": [Write(recordatorio)], "run_time": 0.9},
            {"anims": [Write(paso6)], "run_time": 0.8, "wait": 0.4},
            {"anims": [Write(segunda1)], "run_time": 0.8},
            {"anims": [Write(segunda2)], "run_time": 0.8, "wait": 0.5},
            {"anims": [FadeIn(texto_cero)], "run_time": 0.6},
            {"anims": [Write(eq1)], "run_time": 0.7},
            {"anims": [Write(eq2)], "run_time": 0.7},
            {"anims": [Write(eq3)], "run_time": 0.8, "wait": 0.7},
            {"anims": [FadeIn(texto_signo)], "run_time": 0.6},
            {"anims": [Create(recta), FadeIn(p0), FadeIn(pcrit)], "run_time": 0.9},
            {"anims": [FadeIn(et0), FadeIn(etcrit)], "run_time": 0.6},
            {"anims": [FadeIn(signo_izq)], "run_time": 0.4},
            {"anims": [FadeIn(signo_mid)], "run_time": 0.4},
            {"anims": [FadeIn(signo_der)], "run_time": 0.4},
            {"anims": [Write(conc1)], "run_time": 0.8},
            {"anims": [Write(conc3)], "run_time": 0.8, "wait": 0.9},
            {"anims": [FadeIn(texto_inflexion)], "run_time": 0.8, "wait": 2.0},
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

        bloque_hasta_eq3 = build_block(timeline[0:8])
        bloque_hasta_signo_der = build_block(timeline[8:14])
        bloque_hasta_texto_inflexion = build_block(timeline[14:17])

        repo_root = Path(__file__).resolve().parents[1]
        audio_path = repo_root / "audio" / "E3_4.mp3"
        labels_path = repo_root / "score" / "e3_4.txt"
        tl = Timeline(self, str(audio_path), str(labels_path))

        tl.play_between("hasta_eq3", bloque_hasta_eq3)
        tl.play_between("hasta_signo_der", bloque_hasta_signo_der)
        tl.play_between("hasta_texto_inflexion", bloque_hasta_texto_inflexion)
        tl.wait_until_end()


# Renderizar
# manim -pqm scenes/e3_4.py E3_4

