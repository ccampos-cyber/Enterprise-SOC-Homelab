# Enterprise SOC & Ethical Pentesting Homelab

Laboratorio corporativo simulado enfocado en defensa de datos (Blue Team), endurecimiento de infraestructura (Hardening), monitoreo de registros (SIEM/Logs) y auditoría de seguridad.

## Arquitectura y Módulos Implementados

### Módulo 01: Endurecimiento de Servidor Linux y Automatización de Detección SSH
* *Infraestructura:* Ubuntu Server/Desktop desplegado en red puente aislada.
* *Control de Acceso (Hardening):* Deshabilitación de inicio de sesión root y autenticación por contraseñas; implementación obligatoria de llaves criptográficas Ed25519 (sshd_config.d).
* *Prevención de Intrusiones (IPS):* Despliegue y configuración de Fail2Ban sobre systemd para bloqueo automatizado de ataques de fuerza bruta mediante nftables.
* *Automatización SOC (Python):* Desarrollo de analizador_ssh.py para extracción de telemetría desde /var/log/fail2ban.log y exportación de evidencia forense en formato .csv.
