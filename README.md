# Enterprise SOC & Ethical Pentesting Homelab

Laboratorio corporativo simulado enfocado en defensa de datos (Blue Team), endurecimiento de infraestructura (Hardening), monitoreo de registros (SIEM/Logs) y análisis forense de red.

## Arquitectura y Módulos Implementados

### Módulo 01: Endurecimiento de Servidor Linux y Automatización de Detección SSH
* *Control de Acceso (Hardening):* Deshabilitación de inicio de sesión root y autenticación por contraseñas; uso obligatorio de llaves criptográficas Ed25519 (01-hardening.conf).
* *Prevención de Intrusiones (IPS):* Despliegue de Fail2Ban sobre systemd para bloqueo automatizado de fuerza bruta mediante nftables.
* *Automatización SOC (Python):* Script analizador_ssh.py para extracción de telemetría desde /var/log/fail2ban.log y exportación de reportes .csv.

### Módulo 02: Monitoreo de Integridad de Archivos (FIM) con auditd
* *Vigilancia de Kernel:* Implementación de reglas en soc-fim.rules para auditar modificaciones en /etc/passwd, /etc/shadow y configuraciones críticas de SSH bajo estándares PCI-DSS / ISO 27001.

### Módulo 03: Captura e Inspección de Tráfico de Red (tcpdump & Wireshark)
* *Análisis Forense de Paquetes:* Captura de escaneo de reconocimiento TCP SYN (captura_escaneo.pcap) y verificación de mitigación silenciosa (DROP) mediante UFW.
