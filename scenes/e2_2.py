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


class E2_2(Scene):
    def construct(self):
        BASE_SCALE = 0.7

        # =========================================================
        # 1. FUNCIÓN
        # =========================================================
        funcion = MathTex(
            r"f(x)=\frac{x^3}{3}-\frac{3x^2}{2}"
        ).scale(BASE_SCALE)
        cabecera = VGroup(funcion)

        # =========================================================
        # 2. COLUMNA IZQUIERDA (CRECIMIENTO / DECRECIMIENTO)
        # =========================================================
        paso4 = Tex("4. Crecimiento y decrecimiento").scale(BASE_SCALE)

        derivada = MathTex(
            r"f'(x)=x^2-3x"
        ).scale(BASE_SCALE)

        texto_criticos = Tex(r"¿Dónde \(f'(x)=0\) ó \(f'(x)\) no existe?").scale(BASE_SCALE)

        eq1 = MathTex(r"x^2-3x=0").scale(BASE_SCALE)
        eq2 = MathTex(r"x(x-3)=0").scale(BASE_SCALE)
        eq3 = MathTex(r"x=0 \qquad \text{y} \qquad x=3").scale(BASE_SCALE)
        desarrollo = VGroup(eq1, eq2, eq3).arrange(
            DOWN, aligned_edge=LEFT, buff=0.16
        )

        recta = NumberLine(
            x_range=[-1, 4, 1],
            length=4,
            include_numbers=False,
            include_tip=False,
        )
        etiqueta_0 = MathTex("0").scale(BASE_SCALE)
        etiqueta_3 = MathTex("3").scale(BASE_SCALE)
        punto_0 = Dot(recta.n2p(0), radius=0.05)
        punto_3 = Dot(recta.n2p(3), radius=0.05)

        signo_izq = MathTex("+++", color=ORANGE).scale(BASE_SCALE)
        signo_mid = MathTex("---------", color=ORANGE).scale(BASE_SCALE)
        signo_der = MathTex("+++", color=ORANGE).scale(BASE_SCALE)
        texto_signo = Tex(r"Signo de \(f'(x)\)").scale(BASE_SCALE)

        etiqueta_0.next_to(recta.n2p(0), DOWN, buff=0.12)
        etiqueta_3.next_to(recta.n2p(3), DOWN, buff=0.12)
        signo_izq.move_to(recta.n2p(-0.5) + UP * 0.45)
        signo_mid.move_to(recta.n2p(1.5) + UP * 0.45)
        signo_der.move_to(recta.n2p(3.5) + UP * 0.45)
        texto_signo.next_to(recta, UP, buff=0.4)

        bloque_recta = VGroup(
            texto_signo,
            recta,
            etiqueta_0,
            etiqueta_3,
            punto_0,
            punto_3,
            signo_izq,
            signo_mid,
            signo_der,
        )

        crece = MathTex(
            r"f \text{ crece en }(-\infty,0)\text{ y }(3,\infty)",
            color=YELLOW,
        ).scale(BASE_SCALE)

        decrece = MathTex(
            r"f \text{ decrece en }(0,3)",
            color=YELLOW,
        ).scale(BASE_SCALE)

        col_izq = VGroup(
            paso4,
            derivada,
            texto_criticos,
            desarrollo,
            bloque_recta,
            crece,
            decrece,
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.24)

        # =========================================================
        # 3. COLUMNA DERECHA (EXTREMOS LOCALES)
        # =========================================================
        paso5 = Tex("5. Extremos locales").scale(BASE_SCALE)

        max_local = Tex(
            r"En \(x=0\), \(f'\) cambia de \(+\) a \(-\),\\",
             r"luego hay máximo local, y es"
        ).scale(BASE_SCALE)
        valor_max = MathTex("f(0)=0").scale(BASE_SCALE)

        punto_max = Tex(
            r"\((0,0)\) punto de máximo local.", 
        ).scale(BASE_SCALE)
        punto_max.set_color(YELLOW)

        min_local = Tex(
            r"En \(x=3\), \(f'\) cambia de \(-\) a \(+\), \\",
            r"luego hay mínimo local, y es"
        ).scale(BASE_SCALE)
        valor_min = MathTex(
            r"f(3)=\frac{27}{3}-\frac{27}{2}=9-\frac{27}{2}=-\frac{9}{2}."
        ).scale(BASE_SCALE)

        punto_min = Tex(
            r"\((3,-\frac{9}{2})\) es punto de mínimo local."
        ).scale(BASE_SCALE)
        punto_min.set_color(YELLOW)

        col_der = VGroup(
            paso5,
            max_local,
            valor_max,
            punto_max,
            min_local,
            valor_min,
            punto_min,
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.24)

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
            col_gap=1.0,
        )

        # =========================================================
        # 5. TIMELINE DE ANIMACIONES (ORDEN CONSERVADO)
        # =========================================================
        timeline = [
            {"anims": [Write(funcion)], "run_time": 1.0},
            {"anims": [Write(paso4)], "run_time": 1.0},
            {"anims": [Write(derivada)], "run_time": 0.8, "wait": 0.5},
            {"anims": [FadeIn(texto_criticos)], "run_time": 0.6},
            {"anims": [Write(eq1)], "run_time": 0.6},
            {"anims": [Write(eq2)], "run_time": 0.6},
            {"anims": [Write(eq3)], "run_time": 0.7, "wait": 0.7},
            {"anims": [FadeIn(texto_signo)], "run_time": 0.6},
            {"anims": [Create(recta), FadeIn(punto_0), FadeIn(punto_3)], "run_time": 0.8},
            {"anims": [FadeIn(etiqueta_0), FadeIn(etiqueta_3)], "run_time": 0.5},
            {"anims": [Create(signo_izq), Create(signo_mid), Create(signo_der)], "run_time": 0.8, "wait": 0.8},
            {"anims": [Write(crece)], "run_time": 1.0},
            {"anims": [Write(decrece)], "run_time": 0.8, "wait": 1.0},
            {"anims": [Write(paso5)], "run_time": 1.0},
            {"anims": [FadeIn(max_local)], "run_time": 0.7},
            {"anims": [Write(valor_max)], "run_time": 0.7},
            {"anims": [Write(punto_max)], "run_time": 0.9, "wait": 0.5},
            {"anims": [FadeIn(min_local)], "run_time": 0.7},
            {"anims": [Write(valor_min)], "run_time": 1.0},
            {"anims": [Write(punto_min)], "run_time": 1.0, "wait": 1.0},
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

        bloque_hasta_derivada = build_block(timeline[0:3])
        bloque_hasta_num_criticos = build_block(timeline[3:7])
        bloque_hasta_recta = build_block(timeline[7:11])
        bloque_hasta_intervalos_crecimiento = build_block(timeline[11:13])
        bloque_hasta_max = build_block(timeline[13:17])
        bloque_hasta_min = build_block(timeline[17:20])

        repo_root = Path(__file__).resolve().parents[1]
        audio_path = repo_root / "audio" / "E2-2.mp3"
        labels_path = repo_root / "score" / "e2_2.txt"
        tl = Timeline(self, str(audio_path), str(labels_path))

        tl.play_between("hasta_derivada", bloque_hasta_derivada)
        tl.play_between("hasta_num_criticos", bloque_hasta_num_criticos)
        tl.play_between("hasta_recta", bloque_hasta_recta)
        tl.play_between("hasta_intevalos_crecimiento", bloque_hasta_intervalos_crecimiento)
        tl.play_between("hasta_extremo1", bloque_hasta_max)
        tl.play_between("hasta_extremo2", bloque_hasta_min)
        self.wait(2)
        tl.wait_until_end()


# Renderizar
# manim -pqm scenes/e2_2.py E2_2

