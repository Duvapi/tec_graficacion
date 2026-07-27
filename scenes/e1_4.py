from manim import *
from pathlib import Path
try:
    from scenes.timeline import Timeline
except ModuleNotFoundError:
    from timeline import Timeline


class E1_4(Scene):
    def construct(self):
        BASE_SCALE = 0.7

        # =========================================================
        # 1. CABECERA
        # =========================================================

        enunciado = Tex(
            r"Suponga que \(f\) es derivable en un intervalo abierto \((a, b)\)."
        ).scale(BASE_SCALE)
        enunciado.to_corner(UL, buff=1)

        # =========================================================
        # 2. CONTENIDO DE LA TABLA
        # =========================================================
        regla_crece = MathTex(
            r"f'>0 \;\Rightarrow\; f \text{ crece}", color=YELLOW
        ).scale(BASE_SCALE)
        regla_decrece = MathTex(
            r"f'<0 \;\Rightarrow\; f \text{ decrece}", color=YELLOW
        ).scale(BASE_SCALE)

        regla_arriba = MathTex(
            r"f''>0 \;\Rightarrow\; f \text{ cóncava hacia arriba}", color=YELLOW
        ).scale(BASE_SCALE)
        regla_abajo = MathTex(
            r"f''<0 \;\Rightarrow\; f \text{ cóncava hacia abajo}", color=YELLOW
        ).scale(BASE_SCALE)

        ax_crece = Axes(
            x_range=[-2, 2, 1],
            y_range=[-2, 2, 1],
            x_length=3.0,
            y_length=1.8,
            axis_config={"include_tip": False},
        )
        ax_decrece = Axes(
            x_range=[-2, 2, 1],
            y_range=[-2, 2, 1],
            x_length=3.0,
            y_length=1.8,
            axis_config={"include_tip": False},
        )
        ax_arriba = Axes(
            x_range=[-2, 2, 1],
            y_range=[-1.5, 2.5, 1],
            x_length=3.0,
            y_length=1.8,
            axis_config={"include_tip": False},
        )
        ax_abajo = Axes(
            x_range=[-2, 2, 1],
            y_range=[-2.5, 1.5, 1],
            x_length=3.0,
            y_length=1.8,
            axis_config={"include_tip": False},
        )

        curva_crece = ax_crece.plot(lambda x: 0.7 * x + 0.1, x_range=[-2, 2])
        curva_decrece = ax_decrece.plot(lambda x: -0.7 * x + 0.1, x_range=[-2, 2])
        curva_arriba = ax_arriba.plot(lambda x: 0.35 * x**2 - 0.4, x_range=[-2, 2])
        curva_abajo = ax_abajo.plot(lambda x: -0.35 * x**2 + 0.4, x_range=[-2, 2])

        rows = [
            [regla_crece, regla_arriba],
            [curva_crece, curva_arriba],
            [regla_decrece, regla_abajo],
            [curva_decrece, curva_abajo],
        ]

        tabla = MobjectTable(
            rows,
            col_labels=[
                Text("Crecimiento / Decrecimiento", font_size=24),
                Text("Concavidad", font_size=24),
            ],
            line_config={"stroke_width": 0.8},
            include_outer_lines=True,
        ).scale(BASE_SCALE).shift(DOWN*0.5)
        tabla.get_vertical_lines().set_stroke(width=0.8)
        tabla.get_horizontal_lines().set_stroke(width=0.8)

        # =========================================================
        # 3. TIMELINE SINCRONIZADA (SIN LAYOUT)
        # =========================================================
        repo_root = Path(__file__).resolve().parents[1]
        audio_path = repo_root / "audio" / "E1-4.mp3"
        labels_path = repo_root / "score" / "e1_4.txt"
        tl = Timeline(self, str(audio_path), str(labels_path))

        bloque_tabla_vacia = Succession(
            Write(enunciado),
            AnimationGroup(
                Create(tabla.get_vertical_lines()),
                Create(tabla.get_horizontal_lines()),
                lag_ratio=0.0,
            ),
            Write(tabla.get_col_labels()),
        )

        bloque_llenado = LaggedStart(
            *[FadeIn(entry) for entry in tabla.get_entries_without_labels()],
            lag_ratio=0.45,
        )

        tl.play_between(
            "duracion_total",
            Succession(bloque_tabla_vacia, bloque_llenado),
        )
        self.wait(2.0)
        tl.wait_until_end()


# Renderizar
# manim -pqm scenes/e1_4.py E1_4

