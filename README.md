# Enterprise SOC & Ethical Pentesting Homelab

Laboratorio corporativo simulado enfocado en defensa de datos (Blue Team), endurecimiento de infraestructura (Hardening), monitoreo de registros (SIEM/Logs), análisis forense de red y gestión de vulnerabilidades.

## Arquitectura y Módulos Implementados

### Módulo 01: Endurecimiento de Servidor Linux y Automatización de Detección SSH
* *Control de Acceso (Hardening):* Deshabilitación de root y contraseñas; uso obligatorio de llaves Ed25519, límites de sesión y bloqueo de túneles (01-hardening.conf).
* *Prevención de Intrusiones (IPS):* Fail2Ban sobre systemd para bloqueo automatizado de fuerza bruta mediante nftables.
* *Automatización SOC (Python):* Script analizador_ssh.py para extracción de telemetría y exportación de reportes .csv.

### Módulo 02: Monitoreo de Integridad de Archivos (FIM) con auditd
* *Vigilancia de Kernel:* Reglas en soc-fim.rules auditando modificaciones en /etc/passwd, /etc/shadow y configuraciones críticas de SSH bajo estándares PCI-DSS / ISO 27001.

### Módulo 03: Captura e Inspección de Tráfico de Red (tcpdump & Wireshark)
* *Análisis Forense de Paquetes:* Captura de escaneo de reconocimiento TCP SYN (captura_escaneo.pcap) y verificación de descarte silencioso (DROP) mediante UFW.

### Módulo 04: Evaluación de Vulnerabilidades y Remediación CIS (Lynis & rkhunter)
* *Gestión de Postura de Seguridad:* Auditoría de 260 controles internos elevando el *Hardening Index de 63 a 73* mediante despliegue de rkhunter, políticas UMASK 027 y controles de identidad.
