# Aula 03. Modelo de ameaça e engenharia de detecção

Módulo I. Duração de duas horas.

## Descrição

Descrever ativos, capacidades do adversário e evidência observável. Relacionar a técnica T1110 (*Brute Force*) do *Adversarial Tactics, Techniques, and Common Knowledge* (ATT&CK) às subtécnicas T1110.001 (*Password Guessing*), T1110.002 (*Password Cracking*), T1110.003 (*Password Spraying*) e T1110.004 (*Credential Stuffing*). Formular regras como código no formato Sigma.

## Atividade e entrega

Comparar regras agregadas por conta, endereço de origem e serviço em registros predefinidos. Verificar que a regra por conta sinaliza falhas repetidas na mesma conta e deixa passar o cenário de *password spraying*. Conferir a cobertura da regra por origem nesse segundo cenário. Entregar as regras Sigma e a matriz de cobertura.

## Leituras

- [MITRE, catálogo de técnicas adversariais, técnica T1110](https://attack.mitre.org/techniques/T1110/)
- [SigmaHQ (2025), especificação de regras Sigma](https://sigmahq.io/sigma-specification/specification/sigma-rules-specification.html)
- [SigmaHQ (2025), especificação de regras de correlação](https://sigmahq.io/sigma-specification/specification/sigma-correlation-rules-specification.html)

[Programa do curso](../_programa/) · [Índice das aulas](../README.md)
