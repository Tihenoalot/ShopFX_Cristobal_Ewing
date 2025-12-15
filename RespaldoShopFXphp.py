from pathlib import Path
import shutil
from datetime import datetime

ORIGEN = Path(r"C:\Users\lucia\OneDrive\Escritorio\E_Final")         
REMOTO = Path(r"C:\Users\lucia\OneDrive\Escritorio\Backup")  

PREFIJO = "ShopFX"

def respaldar_php():
    if not ORIGEN.exists():
        print(f"[ERROR] No existe la carpeta ORIGEN: {ORIGEN}")
        return

    REMOTO.mkdir(parents=True, exist_ok=True)

    php_files = sorted(ORIGEN.rglob("*.php"))  
    if not php_files:
        print("[INFO] No se encontraron archivos .php para copiar.")
        return

    marca_tiempo = datetime.now().strftime("%Y%m%d_%H%M%S")
    copiados = 0

    for i, archivo in enumerate(php_files, start=1):
        
        nuevo_nombre = f"{PREFIJO}_{marca_tiempo}_{i:03d}_{archivo.name}"
        destino_archivo = REMOTO / nuevo_nombre

        
        shutil.copy2(archivo, destino_archivo)
        copiados += 1

        print(f"[OK] Copiado: {archivo.name} -> {destino_archivo.name}")

    print(f"\nResumen: {copiados} archivo(s) .php copiado(s) a {REMOTO}")

if __name__ == "__main__":
    respaldar_php()
