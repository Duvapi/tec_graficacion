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


class E3_2(Scene):
    def construct(self):
        BASE_SCALE = 0.7

        # =========================================================
        # 1. CABECERA
        # =========================================================
        #titulo = Tex("Ejemplo 2").scale(BASE_SCALE)
        funcion = MathTex(
            r"f(x)=\frac{x^2-5x+4}{x^2}"
        ).scale(BASE_SCALE)
        paso3 = Tex("3. Asíntotas").scale(BASE_SCALE)

        cabecera = VGroup(funcion, paso3).arrange(
            DOWN, aligned_edge=LEFT, buff=0.16
        )

        # =========================================================
        # 2. COLUMNA IZQUIERDA (ASÍNTOTA VERTICAL)
        # =========================================================
        subt_vertical = Tex("Asíntota vertical").scale(BASE_SCALE)
        texto_candidata2 = Tex(
            r"\(x=0\) es la única recta\\candidata a asíntota vertical."
        ).scale(BASE_SCALE)

        lim1 = MathTex(
            r"\lim_{x\to 0^+} f(x)=\lim_{x\to 0^+}\frac{x^2-5x+4}{x^2}=+\infty"
        ).scale(BASE_SCALE)
        lim2 = MathTex(
            r"\lim_{x\to 0^-} f(x)=\lim_{x\to 0^-}\frac{x^2-5x+4}{x^2}=+\infty"
        ).scale(BASE_SCALE)
        concl_vertical = MathTex(
            r"x=0 \text{ es asíntota vertical.}",
            color=YELLOW,
        ).scale(BASE_SCALE)

        col_izq = VGroup(
            subt_vertical,
            texto_candidata2,
            lim1,
            lim2,
            concl_vertical,
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.17)

        # =========================================================
        # 3. COLUMNA DERECHA (ASÍNTOTA HORIZONTAL)
        # =========================================================
        subt_horizontal = Tex("Asíntota horizontal").scale(BASE_SCALE)
        reescritura = MathTex(
            r"f(x)=\frac{x^2-5x+4}{x^2}=1-\frac{5}{x}+\frac{4}{x^2}"
        ).scale(BASE_SCALE)
        lim_inf = MathTex(
            r"\lim_{x\to\infty} f(x)=\lim_{x\to\infty} \left(1-\frac{5}{x}+\frac{4}{x^2}\right)=1"
        ).scale(BASE_SCALE)
        lim_minf = MathTex(
            r"\lim_{x\to-\infty} f(x)=\lim_{x\to-\infty} \left(1-\frac{5}{x}+\frac{4}{x^2}\right)=1"
        ).scale(BASE_SCALE)
        concl_horizontal = MathTex(
            r"y=1 \text{ es asíntota horizontal.}",
            color=YELLOW,
        ).scale(BASE_SCALE)

        col_der = VGroup(
            subt_horizontal,
            reescritura,
            lim_inf,
            lim_minf,
            concl_horizontal,
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.17)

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
            {"anims": [Write(paso3)], "run_time": 0.8, "wait": 0.4},
            {"anims": [FadeIn(subt_vertical)], "run_time": 0.6},
            {"anims": [FadeIn(texto_candidata2)], "run_time": 0.6},
            {"anims": [Write(lim1)], "run_time": 0.8},
            {"anims": [Write(lim2)], "run_time": 0.8},
            {"anims": [Write(concl_vertical)], "run_time": 0.8, "wait": 0.8},
            {"anims": [FadeIn(subt_horizontal)], "run_time": 0.6},
            {"anims": [Write(reescritura)], "run_time": 0.8},
            {"anims": [Write(lim_inf)], "run_time": 0.8},
            {"anims": [Write(lim_minf)], "run_time": 0.8},
            {"anims": [Write(concl_horizontal)], "run_time": 0.8, "wait": 2.0},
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

        bloque_asintota_vertical = build_block(timeline[0:7])
        bloque_asintota_horizontal = build_block(timeline[7:12])

        repo_root = Path(__file__).resolve().parents[1]
        audio_path = repo_root / "audio" / "E3_2.mp3"
        labels_path = repo_root / "score" / "e3_2.txt"
        tl = Timeline(self, str(audio_path), str(labels_path))

        tl.play_between("asintota_vertical", bloque_asintota_vertical)
        tl.play_between("asintota_horizontal", bloque_asintota_horizontal)
        tl.wait_until_end()


# Renderizar
# manim -pqm scenes/e3_2.py E3_2

