# Aula 01. Conceitos básicos de cibersegurança e inteligência artificial

Módulo I. Duração de duas horas.

## Descrição

A aula apresenta ativo, ameaça, vulnerabilidade, risco, evento, alerta e incidente a partir da proteção de uma conta de acesso. Confidencialidade, integridade e disponibilidade orientam a leitura do caso. A turma acompanha a passagem dos registros de autenticação para uma fila de triagem.

## Atividade e entrega

A turma compara duas regras em mil janelas sintéticas de autenticação. A Regra A sinaliza janelas com quatro ou mais falhas e a Regra B começa em três. A entrega indica qual regra cabe na capacidade de 25 alertas por mil janelas, quais casos ficam de fora e que evidência o analista deve pedir para investigar uma conta sinalizada.

## Material da aula

| Material | Conteúdo |
|---|---|
| [aula_01.pdf](./aula_01.pdf) | Nota de aula, trecho de código explicado, exercícios e resolução |
| [aula_01.tex](./aula_01.tex) | Fonte LaTeX com bibliografia BibTeX incorporada |
| [analise_autenticacao.py](./analise_autenticacao.py) | Geração das janelas e avaliação das regras |
| [assets/janelas_autenticacao.csv](./assets/janelas_autenticacao.csv) | Mil janelas sintéticas com 20 casos investigáveis |
| [assets/metricas_limiares.csv](./assets/metricas_limiares.csv) | Contagens, precisão, sensibilidade e alertas por mil janelas |
| [assets/comparacao_limiares.png](./assets/comparacao_limiares.png) | Gráfico da carga de revisão nos dois limiares |
| [assets/linhas_metricas.tex](./assets/linhas_metricas.tex) | Linhas da tabela de resultados incorporada à nota |

## Reprodução

Execute os comandos abaixo a partir da raiz do repositório. O script grava os quatro arquivos em `aula_01/assets/`. A compilação usa esses arquivos e incorpora um trecho do próprio script à nota.

```bash
cd aula_01
python3 -m pip install matplotlib
python3 analise_autenticacao.py
latexmk -pdf aula_01.tex
```

## Leituras

- Pascoe et al. (2024), *NIST Cybersecurity Framework 2.0*. [DOI](https://doi.org/10.6028/NIST.CSWP.29)
- Nelson et al. (2025), recomendações do NIST para resposta a incidentes. [DOI](https://doi.org/10.6028/NIST.SP.800-61r3)
- Anderson (2020), *Security Engineering*, 3ª ed. [Livro](https://www.cl.cam.ac.uk/archive/rja14/book.html)

[Programa do curso](../_programa/) · [Índice das aulas](../README.md)
