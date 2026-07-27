import subprocess
import os

rutas_videos = [
    'media/videos/e1_1/720p30/E1_1.mp4',
    'media/videos/e1_2/720p30/E1_2.mp4',
    'media/videos/e1_3/720p30/E1_3.mp4',
    'media/videos/e1_4/720p30/E1_4.mp4',
    'media/videos/e1_5/720p30/E1_5.mp4',
    'media/videos/e2_1/720p30/E2_1.mp4',
    'media/videos/e2_2/720p30/E2_2.mp4',
    'media/videos/e2_3/720p30/E2_3.mp4',
    'media/videos/e2_4/720p30/E2_4.mp4',
    'media/videos/e2_5/720p30/E2_5.mp4',
    'media/videos/e3_1/720p30/E3_1.mp4',
    'media/videos/e3_2/720p30/E3_2.mp4',
    'media/videos/e3_3/720p30/E3_3.mp4',
    'media/videos/e3_4/720p30/E3_4.mp4',
    'media/videos/e3_5/720p30/E3_5.mp4',
    'media/videos/e3_6/720p30/E3_6.mp4',
    'media/videos/e4_1/720p30/E4_1.mp4',
    'media/videos/e4_2/720p30/E4_2.mp4',
    'media/videos/e4_3/720p30/E4_3.mp4',
    'media/videos/e4_4/720p30/E4_4.mp4'
]

def concatenar_robusto(nombre_salida="Presentacion_Final.mp4"):
    entradas = []
    filtro_clips = ""
    
    # Verificación de archivos antes de empezar
    for i, ruta in enumerate(rutas_videos):
        if not os.path.exists(ruta):
            print(f"❌ Error: No se encuentra el archivo: {ruta}")
            return
        
        entradas.extend(['-i', ruta])
        # IMPORTANTE: La sintaxis correcta es [{i}:v][{i}:a]
        filtro_clips += f"[{i}:v][{i}:a]"
    
    # n=número total de videos, v=1 salida video, a=1 salida audio
    filtro_final = f"{filtro_clips}concat=n={len(rutas_videos)}:v=1:a=1[v][a]"

    comando = [
        'ffmpeg',
        '-y',
        *entradas,
        '-filter_complex', filtro_final,
        '-map', '[v]',
        '-map', '[a]',
        '-c:v', 'libx264',
        '-crf', '18',           # Calidad media para ensayo: '-crf', '28'  Calidad alta: '-crf', '18'
        '-preset', 'slow',  # Calidad baja para prueba: '-preset', 'ultrafast'  Calidad alta: '-preset', 'slow'
        '-c:a', 'aac',
        '-b:a', '192k',
        '-vsync', '2',          # Fuerza a que cada frame de video coincida con el audio
        nombre_salida
    ]

    print(f"🚀 Procesando {len(rutas_videos)} clips con audio...")
    
    try:
        # Ejecución capturando errores para ver qué dice FFmpeg exactamente
        resultado = subprocess.run(comando, capture_output=True, text=True)
        if resultado.returncode == 0:
            print(f"\n✅ ¡Éxito! Video creado: {nombre_salida}")
        else:
            print("\n❌ FFmpeg reportó un error:")
            print(resultado.stderr)
            
    except Exception as e:
        print(f"\n❌ Error al ejecutar el script: {e}")

if __name__ == "__main__":
    concatenar_robusto()

# ejecuta:
# python unir_reparando_tiempos.py

