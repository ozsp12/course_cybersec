# Programa do curso

O objetivo é desenvolver e avaliar sistemas de detecção para operações de defesa cibernética. O aluno aprende a representar eventos, selecionar atributos disponíveis no momento da triagem, comparar modelos com regras de referência e dimensionar a fila de revisão a partir dos erros observados.

## Projeto de curso

- [Projeto de curso em PDF](./Projeto_de_Curso_Ciberseguranca_e_IA.pdf)
- [Fonte LaTeX com bibliografia BibTeX incorporada](./Projeto_de_Curso_Ciberseguranca_e_IA.tex)

O projeto apresenta o programa aula a aula, o protocolo experimental, os enunciados dos laboratórios, a rubrica do projeto integrador e o roteiro da primeira aula com resolução.

## Carga horária e pré-requisitos

São 22 encontros de duas horas e cerca de quatro horas de trabalho extraclasse para o projeto integrador. O público inclui estudantes e profissionais de segurança da informação, tecnologia e dados. O curso pressupõe noções de Python, incluindo funções, listas e leitura de tabelas.

Cada encontro reserva 10 minutos para retomada, 25 para exposição, 30 para demonstração, 40 para prática e 15 para discussão. O ambiente proposto é Jupyter com Python, NumPy, pandas, Matplotlib e scikit-learn. As práticas usam registros sintéticos, textos simples, atributos tabulares previamente extraídos e agregados de tráfego.

## Módulos

| Módulo | Aulas | Horas | Aplicação central |
|---|---:|---:|---|
| I. Fundamentos de cibersegurança e telemetria | 01–05 | 10 | Representação e auditoria de eventos de autenticação |
| II. Classificação supervisionada em segurança | 06–13 | 16 | Detector de spam e avaliação da fila de alertas |
| III. Perfis de ativos, redução de dimensão e detecção estática | 14–17 | 8 | Agrupamento de ativos e triagem de arquivos |
| IV. Aprendizado profundo e anomalias em redes | 18–20 | 6 | Priorização de janelas de autenticação e tráfego |
| V. Engenharia social e detecção de phishing | 21–22 | 4 | Triagem de indicadores de phishing |

## Laboratórios

| Aula | Caso | Entrega |
|---|---|---|
| [12](../aula_12/) | Detector de spam | Curva precisão–sensibilidade, matriz de confusão e custo de triagem |
| [17](../aula_17/) | Triagem estática de arquivos | Sensibilidade e taxa de falsos positivos em um lote posterior |
| [20](../aula_20/) | Anomalias em redes | Alertas por dia e interpretação de uma variação legítima do tráfego |
| [22](../aula_22/) | Triagem de phishing | Métricas da fila de revisão e da faixa de prioridade alta |

Em cada laboratório, a turma define a unidade de análise, explicita a origem do rótulo e seleciona uma regra de referência. Os grupos relacionados permanecem na mesma partição quando identificáveis. As avaliações temporais usam períodos posteriores para validação e teste. O limiar é escolhido na validação e aplicado ao teste reservado.

## Avaliação

| Entrega | Pontos |
|---|---:|
| [Revisão do aprendizado supervisionado](../aula_13/) | 15 |
| Quatro laboratórios, com 15 pontos por ficha | 60 |
| Projeto integrador | 25 |

No projeto integrador, o aluno escolhe um dos quatro casos e compara uma alteração de dados, atributos ou modelo com a referência. Entrega um notebook reexecutável e um relatório de até duas páginas com a partição, as métricas, a análise de erros, uma decisão de triagem e os limites da avaliação.

[Índice das 22 aulas](../README.md)
