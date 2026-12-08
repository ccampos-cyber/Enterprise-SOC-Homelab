# Módulo 06: Segmentación de Red Virtual y Despliegue de Wazuh SIEM/XDR

## Infraestructura Desplegada en Proxmox VE
* *Segmentación de Red (vmbr1):* Creación de Linux Bridge aislado (10.10.10.0/24) para separar tráfico de laboratorio y auditoría de la red doméstica principal (vmbr0).
* *Servidor Central SIEM (192.168.0.60 / 10.10.10.10):* Despliegue de *Wazuh v4.9.2* (Indexer, Server y Dashboard) sobre contenedor LXC dedicado.
* *Monitoreo de Endpoints:* Integración del agente Ubuntu-SOC-Node01 (192.168.0.17), habilitando visibilidad centralizada de cumplimiento CIS, integridad de archivos (FIM), detección de vulnerabilidades y mapeo al marco *MITRE ATT&CK*.
