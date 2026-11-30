import csv
from datetime import datetime

def analizar_bloqueos(ruta_log):
    ataques_por_ip = {}
    with open(ruta_log, "r") as archivo:
        for linea in archivo:
            if "Ban " in linea:
                ip_atacante = linea.split()[-1]
                ataques_por_ip[ip_atacante] = ataques_por_ip.get(ip_atacante, 0) + 1
    return ataques_por_ip

def exportar_reporte_csv(resultados):
    fecha_actual = datetime.now().strftime("%Y-%m-%d_%H-%M")
    nombre_archivo = f"reporte_soc_{fecha_actual}.csv"
    
    with open(nombre_archivo, mode="w", newline="") as archivo_csv:
        escritor = csv.writer(archivo_csv)
        escritor.writerow(["Fecha_Auditoria", "IP_Atacante", "Total_Bloqueos", "Accion_Tomada"])
        for ip, cantidad in resultados.items():
            escritor.writerow([fecha_actual, ip, cantidad, "Bloqueado por Fail2Ban"])
            
    print(f"\n[OK] Evidencia exportada correctamente a: {nombre_archivo}")

reporte = analizar_bloqueos("/var/log/fail2ban.log")
exportar_reporte_csv(reporte)
