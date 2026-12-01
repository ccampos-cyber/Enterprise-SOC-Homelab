# Módulo 03: Captura e Inspección de Tráfico de Red (Blue Team)

## Resumen del Incidente Simulado
* *Origen del tráfico (Atacante):* 192.168.0.12
* *Objetivo (Servidor):* 192.168.0.17
* *Puertos sondeados:* 21 (FTP), 23 (Telnet), 80 (HTTP), 443 (HTTPS), 445 (SMB), 3389 (RDP)

## Hallazgos Forenses (tcpdump & Wireshark)
1. *Patrón de Reconocimiento:* Se detectaron múltiples paquetes TCP con bandera SYN (Flags [S]) enviados de forma secuencial hacia puertos críticos de administración y transferencia de archivos.
2. *Efectividad del Firewall (UFW):* El servidor aplicó una política de descarte silencioso (DROP), provocando múltiples [TCP Retransmission] en la estación origen sin revelar puertos abiertos ni responder paquetes RST.
3. *Evidencia:* Archivo captura_escaneo.pcap (126 paquetes capturados) analizado en Wireshark.
