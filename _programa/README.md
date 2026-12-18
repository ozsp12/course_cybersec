# Programa do curso

O curso desenvolve e avalia detectores para operações de defesa cibernética. Cada caso vincula a ameaça à telemetria observável e a uma fila de revisão com capacidade finita. O volume de alertas por mil observações, $V_{1000}$, é calculado a partir dos verdadeiros e falsos positivos.

## Projeto de curso

- [Projeto de curso em *Portable Document Format* (PDF)](./Projeto_de_Curso_Ciberseguranca_e_IA.pdf)
- [Fonte LaTeX com bibliografia BibTeX incorporada](./Projeto_de_Curso_Ciberseguranca_e_IA.tex)

O projeto apresenta o programa aula a aula, o protocolo experimental, os enunciados dos laboratórios, a rubrica do projeto integrador e o roteiro da primeira aula com resolução.

## Carga horária e pré-requisitos

São 22 encontros de duas horas, totalizando **44 horas em aula**, e cerca de quatro horas de trabalho extraclasse para o projeto integrador. O público é formado por profissionais de segurança da informação, dados ou engenharia com conhecimentos de estatística básica e experiência em Python com pandas.

Cada encontro reserva 10 minutos para retomada, 25 para exposição, 30 para demonstração, 40 para prática e 15 para discussão. O ambiente proposto é Jupyter com Python, NumPy, pandas, Matplotlib e scikit-learn. As práticas usam registros sintéticos, textos, atributos tabulares previamente extraídos e agregados de tráfego. As extensões recorrem a bases de referência com proveniência documentada.

## Módulos

| Módulo | Aulas | Horas | Aplicação central |
|---|---:|---:|---|
| I. Fundamentos, ameaça e telemetria | 01–05 | 10 | Cobertura de detecção e proveniência dos eventos |
| II. Classificação supervisionada | 06–12 | 14 | Classificação de mensagens e avaliação sob desbalanceamento |
| III. Não supervisionado e arquivos | 13–15 | 6 | Perfis de ativos e triagem estática de arquivos |
| IV. Robustez e redes | 16–19 | 8 | Avaliação temporal, robustez e anomalias em redes |
| V. Engenharia social e modelos de linguagem | 20–22 | 6 | Triagem de *phishing* e de textos com modelos de linguagem |
| **Total** | **22** | **44** | |

## Laboratórios

| Aula | Caso | Entrega |
|---|---|---|
| [11](../aula_11/) | Detector de mensagens indesejadas | Curva precisão–sensibilidade, matriz de confusão, intervalos de Wilson e custo de triagem |
| [15](../aula_15/) | Triagem estática de arquivos | Sensibilidade e taxa de falsos positivos em um lote posterior |
| [19](../aula_19/) | Anomalias em redes | Alertas por dia e interpretação de uma variação legítima do tráfego |
| [21](../aula_21/) | Triagem de *phishing* | Métricas das filas por prioridade e variação da sensibilidade sob perda simulada de dados de coleta |

Em cada laboratório, a turma documenta a unidade de análise, a origem do rótulo e a regra de referência. Os grupos relacionados permanecem na mesma partição quando identificáveis. Nas avaliações temporais, treino, validação e teste seguem a ordem cronológica. Os limiares escolhidos na validação são aplicados ao teste reservado. Os resultados especificam os denominadores das taxas, a carga da fila e os limites da verificação dos rótulos.

## Avaliação

| Entrega | Pontos |
|---|---:|
| [Revisão e consolidação](../aula_12/) | 15 |
| Quatro laboratórios, com 15 pontos por ficha | 60 |
| Projeto integrador | 25 |

No projeto integrador, o aluno escolhe um dos quatro casos e compara uma alteração de dados, atributos ou modelo com a referência. Entrega um caderno Jupyter reexecutável e um relatório de até duas páginas com a partição, as métricas, a análise de erros, a decisão de triagem e os limites da avaliação.

## Extensão planejada

O Módulo VI, **Criptografia aplicada e transição pós-quântica**, é uma extensão opcional prevista para depois dos 22 encontros. O conteúdo inclui inventário criptográfico, os padrões federais dos Estados Unidos para processamento de informação (*Federal Information Processing Standards*, FIPS) [203](https://doi.org/10.6028/NIST.FIPS.203), [204](https://doi.org/10.6028/NIST.FIPS.204) e [205](https://doi.org/10.6028/NIST.FIPS.205) e [troca de chaves híbrida](https://www.rfc-editor.org/rfc/rfc9954.html) no protocolo de segurança da camada de transporte (*Transport Layer Security*, TLS).

[Índice das 22 aulas](../README.md)
