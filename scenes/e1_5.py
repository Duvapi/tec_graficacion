from manim import *
from pathlib import Path
try:
    from scenes.timeline import Timeline
except ModuleNotFoundError:
    from timeline import Timeline


class E1_5(Scene):
    def construct(self):
        BASE_SCALE = 0.7

        # =========================================================
        # 1. CABECERA
        # =========================================================
        titulo = Tex("Guía para el trazado de curvas", color=YELLOW).scale(BASE_SCALE + 0.15)
        titulo.to_edge(UP)

        # =========================================================
        # 2. LISTA DE PASOS
        # =========================================================
        paso1 = Tex(r"1. Dominio").scale(BASE_SCALE)
        paso2 = Tex(r"2. Interceptos con los ejes coordenados").scale(BASE_SCALE)
        paso3 = Tex(r"3. Asíntotas").scale(BASE_SCALE)
        paso4 = Tex(r"4. Intervalos donde la función crece o decrece").scale(BASE_SCALE)
        paso5 = Tex(r"5. Valores máximos y mínimos locales").scale(BASE_SCALE)
        paso6 = Tex(r"6. Concavidad y puntos de inflexión").scale(BASE_SCALE)

        pasos = [paso1, paso2, paso3, paso4, paso5, paso6]
        lista = VGroup(*pasos).arrange(DOWN, aligned_edge=LEFT, buff=0.28)
        lista.next_to(titulo, DOWN, buff=0.55)
        lista.shift(LEFT * 1.1)

        # =========================================================
        # 3. TIMELINE SINCRONIZADA (SIN LAYOUT)
        # =========================================================
        repo_root = Path(__file__).resolve().parents[1]
        audio_path = repo_root / "audio" / "E1-5.mp3"
        labels_path = repo_root / "score" / "e1_5.txt"
        tl = Timeline(self, str(audio_path), str(labels_path))

        secuencia = [
            Write(titulo, run_time=1.0),
            Wait(0.4),
            [FadeIn(paso) for paso in pasos]
        ]

        secuencia.append(Wait(0.5))

        for paso in pasos:
            secuencia.append(
                Indicate(
                    paso,
                    color=YELLOW,
                    scale_factor=1.03,
                    run_time=0.65,
                )
            )

        secuencia.append(Wait(2.0))

        tl.play_between("duracion_total", Succession(*secuencia))
        tl.wait_until_end()


# Renderizar
# manim -pql scenes/e1_5.py E1_5

