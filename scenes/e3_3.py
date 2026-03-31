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


class E3_3(Scene):
    def construct(self):
        BASE_SCALE = 0.7

        # =========================================================
        # 1. CABECERA
        # =========================================================
        #titulo = Tex("Ejemplo 2").scale(BASE_SCALE)
        funcion = MathTex(
            r"f(x)=\frac{x^2-5x+4}{x^2}"
        ).scale(BASE_SCALE)
        paso4 = Tex("4. Crecimiento y decrecimiento").scale(BASE_SCALE)

        cabecera = VGroup(funcion, paso4).arrange(
            DOWN, aligned_edge=LEFT, buff=0.16
        )

        # =========================================================
        # 2. COLUMNA IZQUIERDA (CRECIMIENTO / DECRECIMIENTO)
        # =========================================================
        reescritura = MathTex(
            r"f(x)=1-\frac{5}{x}+\frac{4}{x^2}"
        ).scale(BASE_SCALE)
        derivada1 = MathTex(
            r"f'(x)=\frac{5}{x^2}-\frac{8}{x^3}"
        ).scale(BASE_SCALE)
        derivada2 = MathTex(
            r"f'(x)=\frac{5x-8}{x^3}"
        ).scale(BASE_SCALE)

        texto_critico = Tex(
            r"¿Dónde \(f'(x)=0\) ó \(f'(x)\) no existe?"
        ).scale(BASE_SCALE)
        eq1 = MathTex(r"\frac{5x-8}{x^3}=0 \text{ ó } x^3=0").scale(BASE_SCALE)
        eq2 = MathTex(r"5x-8=0 \text{ ó } x=0").scale(BASE_SCALE)
        eq2a = MathTex(r"x=\frac{8}{5} \text{ ó } x=0").scale(BASE_SCALE)
        eq3 = MathTex(r"x=\frac{8}{5} \text{ es número crítico.}").scale(BASE_SCALE)

        recta = NumberLine(
            x_range=[-3, 4, 1],
            length=5.5,
            include_numbers=False,
            include_tip=False,
        )
        p0 = Dot(recta.n2p(0), radius=0.05)
        pcrit = Dot(recta.n2p(1.6), radius=0.05)

        et0 = MathTex("0").scale(BASE_SCALE)
        etcrit = MathTex(r"\frac{8}{5}").scale(BASE_SCALE)
        et0.next_to(p0, DOWN, buff=0.1)
        etcrit.next_to(pcrit, DOWN, buff=0.1)

        signo_izq = MathTex("++++++", color=ORANGE).scale(BASE_SCALE)
        signo_mid = MathTex("----", color=ORANGE).scale(BASE_SCALE)
        signo_der = MathTex("++++++", color=ORANGE).scale(BASE_SCALE)
        signo_izq.move_to(recta.n2p(-1.5) + UP * 0.38)
        signo_mid.move_to(recta.n2p(0.8) + UP * 0.38)
        signo_der.move_to(recta.n2p(2.8) + UP * 0.38)

        texto_signo = Tex(r"Signo de \(f'(x)\)").scale(BASE_SCALE)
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
            signo_der,
        )

        crece = MathTex(
            r"f \text{ crece en }(-\infty,0)\text{ y }\left(\frac{8}{5},\infty\right)",
            color=YELLOW,
        ).scale(BASE_SCALE)
        decrece = MathTex(
            r"f \text{ decrece en }\left(0,\frac{8}{5}\right)",
            color=YELLOW,
        ).scale(BASE_SCALE)

        col_izq = VGroup(
            reescritura,
            derivada1,
            derivada2,
            texto_critico,
            eq1,
            eq2,
            eq2a,
            eq3,
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.16)

        # =========================================================
        # 3. COLUMNA DERECHA (EXTREMO LOCAL)
        # =========================================================
        paso5 = Tex("5. Extremos locales").scale(BASE_SCALE)
        extremo = Tex(
            r"En \(x=\frac{8}{5}\), \(f'\) cambia de \(-\) a \(+\),"
        ).scale(BASE_SCALE)
        extremo2 = Tex(
            r"\(f(\frac{8}{5})=-\frac{9}{16}\) es mínimo local.", color=YELLOW
        ).scale(BASE_SCALE)

        col_der = VGroup(
            bloque_recta,
            crece,
            decrece,
            paso5,
            extremo,
            extremo2,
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
            {"anims": [Write(funcion)], "run_time": 0.9},
            {"anims": [Write(paso4)], "run_time": 0.8, "wait": 0.4},
            {"anims": [Write(reescritura)], "run_time": 0.8},
            {"anims": [Write(derivada1)], "run_time": 0.8},
            {"anims": [Write(derivada2)], "run_time": 0.8, "wait": 0.6},
            {"anims": [FadeIn(texto_critico)], "run_time": 0.6},
            {"anims": [Write(eq1)], "run_time": 0.7},
            {"anims": [Write(eq2)], "run_time": 0.7},
            {"anims": [Write(eq2a)], "run_time": 0.7},
            {"anims": [Write(eq3)], "run_time": 0.7},
            {"anims": [FadeIn(texto_signo)], "run_time": 0.6},
            {"anims": [Create(recta), FadeIn(p0), FadeIn(pcrit)], "run_time": 0.9},
            {"anims": [FadeIn(et0), FadeIn(etcrit)], "run_time": 0.6},
            {"anims": [FadeIn(signo_izq)], "run_time": 0.4},
            {"anims": [FadeIn(signo_mid)], "run_time": 0.4},
            {"anims": [FadeIn(signo_der)], "run_time": 0.4, "wait": 0.8},
            {"anims": [Write(crece)], "run_time": 0.9},
            {"anims": [Write(decrece)], "run_time": 0.8, "wait": 0.9},
            {"anims": [Write(paso5)], "run_time": 0.8},
            {"anims": [FadeIn(extremo)], "run_time": 0.7},
            {"anims": [FadeIn(extremo2)], "run_time": 0.7, "wait": 2.0},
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

        bloque_hasta_texto_critico = build_block(timeline[0:5])
        bloque_hasta_eq3 = build_block(timeline[5:9])
        bloque_hasta_decrece = build_block(timeline[9:18])
        bloque_hasta_extremo2 = build_block(timeline[18:21])

        repo_root = Path(__file__).resolve().parents[1]
        audio_path = repo_root / "audio" / "E3_3.mp3"
        labels_path = repo_root / "score" / "e3_3.txt"
        tl = Timeline(self, str(audio_path), str(labels_path))

        tl.play_between("hasta_texto_critico", bloque_hasta_texto_critico)
        tl.play_between("hasta_eq3", bloque_hasta_eq3)
        tl.play_between("hasta_decrece", bloque_hasta_decrece)
        tl.play_between("hasta_extremo2", bloque_hasta_extremo2)
        tl.wait_until_end()


# Renderizar
# manim -pql scenes/e3_3.py E3_3

