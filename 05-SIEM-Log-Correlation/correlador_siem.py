import csv
from datetime import datetime

def obtener_ips_bloqueadas(ruta_fail2ban):
    ips = set()
    try:
        with open(ruta_fail2ban, "r") as f:
            for linea in f:
                if "Ban " in linea:
                    ips.add(linea.split()[-1])
    except FileNotFoundError:
        pass
    return ips

def obtener_alertas_integridad(ruta_audit):
    eventos_fim = []
    try:
        with open(ruta_audit, "r") as f:
            for linea in f:
                if "identidad_usuarios" in linea or "credenciales_sistema" in linea or "integridad_ssh" in linea:
                    eventos_fim.append(linea.strip()[:120])
    except FileNotFoundError:
        pass
    return eventos_fim

def generar_alerta_correlacionada():
    ips_maliciosas = obtener_ips_bloqueadas("/var/log/fail2ban.log")
    alertas_fim = obtener_alertas_integridad("/var/log/audit/audit.log")
    fecha = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    print("=" * 50)
    print(f" REPORTE DE CORRELACION MINI-SIEM | {fecha}")
    print("=" * 50)
    print(f"[1] IPs Atacantes Bloqueadas (Perimetro): {len(ips_maliciosas)} -> {list(ips_maliciosas)}")
    print(f"[2] Alertas de Integridad de Archivos (Host): {len(alertas_fim)} eventos detectados")
    if ips_maliciosas and alertas_fim:
        nivel = "CRITICO (Posible Intrusion + Modificacion de Sistema)"
    elif ips_maliciosas or alertas_fim:
        nivel = "MEDIO (Actividad Sospechosa Contenida)"
    else:
        nivel = "BAJO (Operacion Normal)"
    print(f"[3] Nivel de Riesgo Correlacionado: {nivel}")
    print("=" * 50)

generar_alerta_correlacionada()
