# Enterprise SOC & Ethical Pentesting Homelab

Laboratorio corporativo simulado desplegado sobre hipervisor Bare-Metal *Proxmox VE* (AMD Ryzen 7 PRO), enfocado en defensa de datos (Blue Team), endurecimiento de infraestructura (Hardening), monitoreo de registros (SIEM/XDR), análisis forense de red y gestión de vulnerabilidades.

## Arquitectura y Módulos Implementados

### Infraestructura Base: Virtualización Bare-Metal (Proxmox VE)
* *Hipervisor:* Servidor físico dedicado (Proxmox VE) con segmentación de red virtual (vmbr0 / vmbr1) para entornos de producción, monitoreo SIEM y nube privada autoalojada.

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

### Módulo 05: Motor de Correlación Unificada de Logs (Mini-SIEM en Python)
* *Correlación Multi-Fuente:* Script correlador_siem.py que cruza bloqueos perimetrales (fail2ban.log) con eventos de integridad de archivos (audit.log) para clasificar incidentes por nivel de riesgo.

### Módulo 06: Segmentación de Red Virtual y Despliegue de Wazuh SIEM/XDR
* *Operaciones SOC Centralizadas:* Implementación de *Wazuh v4.9.2* en red segmentada (vmbr1) con agente activo en Ubuntu-SOC-Node01 para correlación de alertas y mapeo *MITRE ATT&CK*.
