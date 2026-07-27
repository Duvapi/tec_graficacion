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


class E1_1(Scene):
    def construct(self):
        BASE_SCALE = 0.7

        # =========================================================
        # 1. CABECERA
        # =========================================================
        titulo = Tex("Técnicas de graficación", color=YELLOW).scale(BASE_SCALE*1.5)
        pregunta = Tex(
            r"¿Tabular es una técnica suficiente para describir la gráfica de una curva?"
        ).scale(BASE_SCALE)
        funcion = MathTex(
            r"g(x)=\begin{cases}"
            r"x^2\sin\left(\frac{1}{x}\right) & \text{si } x \neq 0 \\"
            r"0 & \text{si } x = 0"
            r"\end{cases}"
        ).scale(BASE_SCALE)

        cabecera = VGroup(titulo, pregunta, funcion).arrange(
            DOWN, aligned_edge=LEFT, buff=0.14
        )

        # =========================================================
        # 2. COLUMNA IZQUIERDA (EJES)
        # =========================================================
        ax = Axes(
            x_range=[-1.2, 1.2, 0.5],
            y_range=[-1.1, 1.1, 0.5],
            x_length=6.8,
            y_length=3.9,
            axis_config={"include_tip": True},
        ).scale(1.2)
        axis_labels = ax.get_axis_labels(
            x_label=MathTex("x").scale(BASE_SCALE),
            y_label=MathTex("y").scale(BASE_SCALE),
        )
        col_izq = VGroup(ax, axis_labels)

        # =========================================================
        # 3. COLUMNA DERECHA (TABLA)
        # =========================================================
        tabla = MathTable(
            [
                [r"-1", r"-0.84"],
                [r"-0.5", r"-0.23"],
                [r"0", r"0"],
                [r"0.5", r"0.23"],
                [r"1", r"0.84"],
            ],
            col_labels=[MathTex("x"), MathTex("g(x)")],
            include_outer_lines=True,
            h_buff=1.0,
            v_buff=0.55,
        ).scale(0.6)

        etiqueta_tabla = Tex("Algunos valores").scale(BASE_SCALE)
        col_der = VGroup(etiqueta_tabla, tabla).arrange(
            DOWN, aligned_edge=LEFT, buff=0.18
        )

        # =========================================================
        # 4. LAYOUT GENERAL (RETÍCULA FIJA)
        # =========================================================
        apply_two_column_layout(
            cabecera,
            col_izq,
            col_der,
            margin_x=0.7,
            margin_top=0.5,
            margin_bottom=0.25,
            header_height=2.35,
            header_body_gap=0.3,
            col_gap=0.9,
        )

        # =========================================================
        # 5. DATOS TABLA -> PUNTOS
        # =========================================================
        datos = [
            (-1.0, -0.84),
            (-0.5, -0.23),
            (0.0, 0.0),
            (0.5, 0.23),
            (1.0, 0.84),
        ]

        filas = tabla.get_rows()
        puntos = VGroup()
        guias_por_fila = []

        for x, y in datos:
            p = ax.c2p(x, y)
            punto = Dot(p, radius=0.055, color=YELLOW)

            guia_x = DashedLine(ax.c2p(x, 0), p, dash_length=0.05).set_stroke(width=1.5)
            guia_y = DashedLine(ax.c2p(0, y), p, dash_length=0.05).set_stroke(width=1.5)
            guias = VGroup(guia_x, guia_y)

            puntos.add(punto)
            guias_por_fila.append(guias)

        puntos_curva = [ax.c2p(x, y) for x, y in datos]
        curva_tentativa = VMobject()
        curva_tentativa.set_points_smoothly(puntos_curva)
        curva_tentativa.set_stroke(BLUE, width=4)

        # =========================================================
        # 6. TIMELINE SINCRONIZADA CON AUDIO
        # =========================================================
        repo_root = Path(__file__).resolve().parents[1]
        audio_path = repo_root / "audio" / "E1-1.mp3"
        labels_path = repo_root / "score" / "e1_1.txt"
        tl = Timeline(self, str(audio_path), str(labels_path))

        intro_anim = Succession(
            Write(titulo),
            Wait(0.1),
            Write(pregunta),
            Wait(0.1),
            Write(funcion),
        )

        tabla_steps = [
            AnimationGroup(Create(ax), FadeIn(axis_labels), lag_ratio=0.0),
            AnimationGroup(FadeIn(etiqueta_tabla), Create(tabla), lag_ratio=0.0),
        ]

        for i in range(len(datos)):
            tabla_steps.append(
                AnimationGroup(
                    Indicate(filas[i + 1], scale_factor=1.08),
                    Create(guias_por_fila[i]),
                    FadeIn(puntos[i]),
                    lag_ratio=0.0,
                )
            )

        tabla_steps.append(Create(curva_tentativa))
        tabla_anim = Succession(*tabla_steps)

        tl.play_between("pregunta", intro_anim)
        tl.play_sync("tabla_grafica", tabla_anim)
        tl.wait_until_end()


# Renderizar
# manim -pqm scenes/e1_1.py E1_1

