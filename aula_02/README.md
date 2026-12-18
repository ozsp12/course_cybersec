# Aula 02. Fontes de telemetria

Módulo I. Duração de duas horas.

## Descrição

Interpretar os eventos 4624 e 4625 da auditoria de segurança do Windows, registros de autenticação do Linux em `auth.log`, quando configurado, e registros de conexão do Zeek em `conn.log`. Distinguir relógio da fonte, instante de ingestão, fuso horário e proveniência.

## Atividade e entrega

Normalizar recortes de eventos em um esquema comum com conta, máquina, horário, resultado e fonte. Entregar o dicionário de dados, com regras para horários ausentes, conversão de fuso e identificação do coletor.

## Leituras

- [Kent e Souppaya (2006), *Guide to Computer Security Log Management*](https://doi.org/10.6028/NIST.SP.800-92)
- [Microsoft, documentação do evento de acesso bem-sucedido 4624](https://learn.microsoft.com/en-us/previous-versions/windows/it-pro/windows-10/security/threat-protection/auditing/event-4624)
- [Microsoft, documentação do evento de falha de acesso 4625](https://learn.microsoft.com/en-us/previous-versions/windows/it-pro/windows-10/security/threat-protection/auditing/event-4625)
- [Projeto Debian, documentação da coleta de registros com `syslog`](https://www.debian.org/doc/manuals/debian-handbook/sect.syslog.en.html)
- [Zeek, documentação dos registros de conexão](https://docs.zeek.org/en/current/reference/logs/conn.html)

[Programa do curso](../_programa/) · [Índice das aulas](../README.md)
