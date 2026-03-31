# Tecnicas de graficacion

Proyecto de animaciones con **Manim** para una presentacion sobre tecnicas de graficacion, con narracion en audio y sincronizacion por marcas de tiempo (`score`).

## Estructura del repositorio

- `scenes/`: escenas en Python (`E1_1` ... `E4_4`), utilidades de layout y timeline.
- `audio/`: narraciones `.mp3` (versionadas con Git LFS).
- `score/`: etiquetas de tiempo para sincronizar audio y animaciones.
- `latex/`: fuentes y compilados del documento base.
- `guion/`: PDFs del guion.
- `media/`: salida de render de Manim (ignorada por Git).

## Requisitos

- Python 3.10 o superior.
- `manim` (Community Edition).
- `numpy`.
- FFmpeg en `PATH`.
- LaTeX instalado (recomendado; las escenas usan `Tex` y `MathTex`).
- Git LFS (para descargar/subir `audio/*.mp3`).

## Configuracion rapida (Windows PowerShell)

```powershell
git clone https://github.com/Duvapi/tec_graficacion.git
cd tec_graficacion

git lfs install
git lfs pull

python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install manim numpy
```

## Formato de los archivos `score`

Cada linea usa:

```text
inicio<TAB>fin<TAB>etiqueta
```

Ejemplo (`score/e1_1.txt`):

```text
0.000000    16.856277   pregunta
16.856277   29.335510   tabla_grafica
```

## Renderizar escenas

Escena individual:

```powershell
manim -pql scenes/e1_1.py E1_1
```

Render en lote (todas las escenas `e*.py`):

```powershell
Get-ChildItem scenes\e*.py | Sort-Object Name | ForEach-Object {
  $base = [System.IO.Path]::GetFileNameWithoutExtension($_.Name)
  $scene = $base.ToUpper()
  manim -ql $_.FullName $scene
}
```

## Unir todos los clips

El script `scenes/unir_reparando_tiempos.py` concatena los MP4 esperados en `media/videos/...` usando FFmpeg:

```powershell
python scenes/unir_reparando_tiempos.py
```

Salida por defecto: `Presentacion_Final.mp4` en la raiz del proyecto.

## Notas

- `media/` esta ignorado en `.gitignore` para no versionar renders.
- `Presentacion_Final3.mp4` esta ignorado por ser export final local.
- Los `.mp3` en `audio/` se administran con Git LFS (`.gitattributes`).
