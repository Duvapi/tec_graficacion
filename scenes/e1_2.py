from manim import *
from pathlib import Path
import numpy as np
try:
    from scenes.timeline import Timeline
except ModuleNotFoundError:
    from timeline import Timeline


class E1_2(Scene):
    def construct(self):
        BASE_SCALE = 0.7

        def decimales_para_step(step):
            if step >= 0.1:
                return 1
            if step >= 0.01:
                return 2
            if step >= 0.001:
                return 3
            return 4

        def numeros_simetricos(max_val, step):
            n = int(round(max_val / step))
            vals = np.arange(-n, n + 1) * step
            return np.round(vals, 6)

        def construir_ejes(x_max, y_max, x_step, y_step, ref):
            ejes = Axes(
                x_range=[-x_max, x_max, x_step],
                y_range=[-y_max, y_max, y_step],
                x_length=8,
                y_length=4.8,
                axis_config={"include_tip": True},
                x_axis_config={
                    "include_numbers": True,
                    "numbers_to_include": numeros_simetricos(x_max, x_step),
                    "font_size": 24,
                    "decimal_number_config": {
                        "num_decimal_places": decimales_para_step(x_step)
                    },
                },
                y_axis_config={
                    "include_numbers": True,
                    "numbers_to_include": numeros_simetricos(y_max, y_step),
                    "font_size": 24,
                    "decimal_number_config": {
                        "num_decimal_places": decimales_para_step(y_step)
                    },
                },
            )
            ejes.next_to(ref, DOWN, buff=0.85).shift(RIGHT * 4)
            return ejes

        def g(x):
            return x**2 * np.sin(1 / x)

        def grafica_oscilatoria(ejes, x_max, epsilon, muestras=2200):
            xs_izq = np.linspace(-x_max, -epsilon, muestras // 2)
            xs_der = np.linspace(epsilon, x_max, muestras // 2)

            curva_izq = VMobject(color=BLUE)
            curva_izq.set_points_as_corners([ejes.c2p(x, g(x)) for x in xs_izq])

            curva_der = VMobject(color=BLUE)
            curva_der.set_points_as_corners([ejes.c2p(x, g(x)) for x in xs_der])

            return VGroup(curva_izq, curva_der).set_stroke(width=2.2)

        # =========================================================
        # 1. CABECERA
        # =========================================================

        funcion = MathTex(
            r"g(x)=\begin{cases}"
            r"x^2\sin\left(\frac{1}{x}\right) & \text{si } x \neq 0 \\"
            r"0 & \text{si } x = 0"
            r"\end{cases}"
        ).scale(BASE_SCALE)
        funcion.to_corner(UL, buff=1.0)

        # =========================================================
        # 2. EJES + GRÁFICA BASE
        # =========================================================
        ax = construir_ejes(x_max=1.0, y_max=1.0, x_step=0.3, y_step=0.3, ref=funcion)
        labels = ax.get_axis_labels(
            x_label=MathTex("x").scale(BASE_SCALE),
            y_label=MathTex("y").scale(BASE_SCALE),
        )

        grafica = grafica_oscilatoria(
            ax,
            x_max=1.0,
            epsilon=0.03,
            muestras=2200,
        )

        # =========================================================
        # 3. NIVELES DE ACERCAMIENTO SUCESIVO
        # =========================================================
        n_niveles = 50
        x_vals = np.geomspace(0.90, 0.15, n_niveles)
        y_vals = np.geomspace(0.90, 0.03, n_niveles)
        eps_vals = np.geomspace(0.010, 0.0015, n_niveles)

        niveles = []
        for x_max, y_max, eps in zip(x_vals, y_vals, eps_vals):
            niveles.append(
                {
                    "x_max": float(x_max),
                    "y_max": float(y_max),
                    "x_step": float(x_max / 3),
                    "y_step": float(y_max / 3),
                    "eps": float(eps),
                }
            )

        # =========================================================
        # 4. TIMELINE SINCRONIZADA (SIN LAYOUT)
        # =========================================================
        repo_root = Path(__file__).resolve().parents[1]
        audio_path = repo_root / "audio" / "E1-2.mp3"
        labels_path = repo_root / "score" / "e1_2.txt"
        tl = Timeline(self, str(audio_path), str(labels_path))

        animaciones = [
            Write(funcion, run_time=1.0),
        ]

        for nivel in niveles:
            ax_sig = construir_ejes(
                x_max=nivel["x_max"],
                y_max=nivel["y_max"],
                x_step=nivel["x_step"],
                y_step=nivel["y_step"],
                ref=funcion,
            )
            labels_sig = ax_sig.get_axis_labels(
                x_label=MathTex("x").scale(BASE_SCALE),
                y_label=MathTex("y").scale(BASE_SCALE),
            )
            grafica_sig = grafica_oscilatoria(
                ax_sig,
                x_max=nivel["x_max"],
                epsilon=nivel["eps"],
                muestras=2400,
            )

            animaciones.append(
                AnimationGroup(
                    Transform(ax, ax_sig),
                    Transform(labels, labels_sig),
                    Transform(grafica, grafica_sig),
                    lag_ratio=0.0,
                    run_time=0.1,
                )
            )

        animaciones.append(Wait(0.7))
        secuencia = Succession(*animaciones)

        tl.play_between("duracion_total", secuencia)
        tl.wait_until_end()


# Renderizar
# manim -pqm scenes/e1_2.py E1_2

