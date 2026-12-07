# Uso de LLMs e RAG na Rastreabilidade entre Requisitos Funcionais e Código-Fonte: Uma Revisão Sistemática

Repositório de artefatos e pacote de replicação da Revisão Sistemática da Literatura (RSL) desenvolvida na disciplina de **Qualidade de Software** (Universidade Federal do Ceará — Campus de Quixadá, 2026).

## Autores

- **Cicero Higor de Medeiros Carnaúba** — `higormc2015@gmail.com`
- **Emilly Pinheiro** — `emillywpinheiro@gmail.com`
- **Layssa Oliveira** — `layssaoliveira26@alu.ufc.br`

---

## Sobre o Estudo

A revisão sintetiza evidências recentes (**2024–2026**) sobre o uso de **Grandes Modelos de Linguagem (LLMs)** e **Geração Aumentada por Recuperação (RAG)** na recuperação e validação de elos de rastreabilidade entre **requisitos funcionais** e **código-fonte**, conduzida segundo o protocolo de Kitchenham e Charters (2007) e relatada conforme o PRISMA 2020.

### Questões de Pesquisa

- **QP1 (Arquiteturas):** Quais LLMs e arquiteturas baseadas em RAG são empregados na rastreabilidade entre requisitos funcionais e código-fonte, e como integram a especificação em linguagem natural e o código (granularidade, grafos, prompts e verificação)?
- **QP2 (Eficácia):** Qual a eficácia empírica reportada (Precisão, Revocação, F1) e como ela se compara às baselines tradicionais?
- **QP3 (Limitações):** Quais limitações práticas são reportadas na leitura do código (janela de contexto, alucinações, múltiplos arquivos, custo) e como os datasets avaliados condicionam esses resultados?
- **QP4 (Qualidade e Revisão):** De que maneira as abordagens apoiam a revisão e a auditoria de código e quais características da norma ISO/IEC 25010 são impactadas?

---

## Processo de Busca e Seleção (PRISMA 2020)

As buscas foram executadas via acesso institucional **CAPES/CAFe** entre 21/11/2026 e 28/11/2026, com filtro temporal de **2024–2026**, nas cinco bases científicas abaixo:

| Etapa PRISMA | Base / Critério | Quantidade | Observações |
| :--- | :--- | :---: | :--- |
| Identificação | SpringerLink | 135 | Busca em 21/11/2026 (*Research article + Conference paper*) |
| Identificação | IEEE Xplore | 22 | Busca em 28/11/2026 (*Conferences + Journals; All Metadata*) |
| Identificação | SBC OpenLib (SOL) | 8 | Busca em 21/11/2026 (Inglês + Português) |
| Identificação | ScienceDirect (Elsevier) | 7 | Busca em 21/11/2026 (*Title/Abstract/Keywords*) |
| Identificação | ACM Digital Library | 3 | Busca em 21/11/2026 (*ACM Full-Text Collection; Abstract*) |
| **Total Identificado** | **5 bases** | **175** | `135 + 22 + 8 + 7 + 3` |
| Duplicatas | Removidas (CE5) | -4 | Resolvidas no Rayyan (0 pendentes) |
| Triagem (Título/Resumo) | Avaliados às cegas | 171 | Excluídos 154 por consenso unânime dos 3 revisores |
| Elegibilidade (Texto Completo) | Selecionados para leitura + QA | 17 | Excluídos 5 na leitura completa (`S01`, `S02`, `S05`, `S06`, `S07`) |
| **Inclusão Final** | **Estudos Primários na Síntese** | **12** | `S03`, `S04`, `S08`–`S17` |

### Critérios de Inclusão e Exclusão

- **CI1:** Propõe ou avalia empiricamente LLMs ou RAG na recuperação/validação de rastreabilidade.
- **CI2:** Envolve requisitos (ou especificações funcionais) vinculados explicitamente a código-fonte.
- **CI3:** Apresenta avaliação empírica com resultados verificáveis.
- **CI4:** Publicado entre 2024 e 2026 em inglês ou português.
- **CE1:** Rastreabilidade sem código-fonte (ex.: apenas texto–texto, projeto, UML, testes ou regulações).
- **CE2:** Uso exclusivo de RI clássica ou ML/PLN tradicional sem LLMs ou RAG.
- **CE3:** Estudo secundário ou terciário.
- **CE4:** Resumos (< 4 páginas), pôsteres, editoriais, tutoriais ou *vision papers* sem validação empírica.
- **CE5:** Estudo duplicado ou versão anterior de artigo estendido.
- **CE6:** Texto completo inacessível via CAPES CAFe ou preprint aberto.

### Avaliação de Qualidade (QA1–QA5)

Cada estudo elegível foi pontuado de `0` a `1,0` em cinco critérios (nota máxima `5,0`; corte `>= 2,5`):

- **QA1:** Arquitetura LLM/RAG clara e reproduzível (modelo, prompt/recuperação e granularidade do código).
- **QA2:** Datasets ou projetos avaliados bem documentados (tamanho, linguagem, origem).
- **QA3:** Uso de métricas padronizadas (Precisão, Revocação, F1/F2, MAP) com comparação contra baseline.
- **QA4:** Discussão explícita de limitações na leitura de código ou ameaças à validade.
- **QA5:** Pacote de replicação aberto ou discussão prática para revisão/qualidade.

---

## Estudos Primários Incluídos (12)

| ID | Estudo (Ano) | Modelos / Base | Arquitetura | Conjuntos de dados | Métricas reportadas | QA |
| :--- | :--- | :--- | :--- | :--- | :--- | :---: |
| **S03** | Jiang et al. (2026) | GPT-4o, Gemini-2.5-Flash, DeepSeek-Chat, Qwen2.5-Coder-32B | RAG + Prompt XML + Verificação Formal | Lustre examples, Kind2, VeCoGen, WSDS | 85,1%–88,4% | 5,0 |
| **S04** | Ali et al. (2025) | Llama 3, M3-Embedding | RAG híbrido (BM25 + vetor + grafo Neo4j) | eTour, iTrust, SMOS, eANCI | 20,9%–33,4% | 5,0 |
| **S08** | Zhang et al. (2026) | GPT-4o, GPT-3.5 Turbo, Claude 3 Opus, Gemini 1.5 Pro; Jina-v2 | Data Augmentation bidirecional via LLM + ajuste fino de encoder | iTrust, eTour, EBT, RETRO.NET | 75,7%–87,1% | 5,0 |
| **S09** | Wang et al. (2025) | GPT-3.5; SimCSE (RoBERTa-large) | Prompt CoT + embeddings + reordenação | iTrust, eTour, eANCI, SMOS | Sem F1 (F2: 18,1%–41,9%) | 3,0 |
| **S10** | Fuchß et al. (2025) | GPT-4o, GPT-4o mini; text-embedding-3-large | RAG + classificação por LLM (KISS / CoT) | SMOS, eTour, iTrust, Dronology | 24,1%–52,6% | 5,0 |
| **S11** | Long e Yin (2026) | DeepSeek v4-pro, deepseek-chat; text-embedding-v4 | RAG + prompt com perfil do dataset (DAPM) | iTrust, eANCI, eTour | 24,7%–64,7% | 4,0 |
| **S12** | Gattupalli e Paliwal (2026) | GPT-4, Claude, Llama; Sentence-BERT | RAG + prompting zero-shot | MindsDB | Não reporta | 2,5 |
| **S13** | Ma et al. (2026) | DeepSeek-V3.2, doubao-seed-1-6-lite; text-embedding-3-large | Multiagente + RAG híbrido (BM25 + grafo) | SMOS, eTour, iTrust, Dronology | 25,3%–59,3% | 4,0 |
| **S14** | Wang et al. (2026) | DeepSeek-V3.1-Terminus | Autorreflexão + RAG adaptativo + decomposição em 4 camadas | iTrust, eTour, SMOS, eANCI, RETRO.NET | 71,3%–75,9% | 4,5 |
| **S15** | North et al. (2024) | WizardCoder, CodeLlama | Explicabilidade por gradientes + reprompt | HumanEval | pass@1 (sem F1) | 4,0 |
| **S16** | Li et al. (2026) | Claude Sonnet 4, GPT-4o, Gemini 2.5 Flash; Voyage-code-3 | RAG (FAISS) + votação entre 3 LLMs + revisão humana | Sistema industrial proprietário (DWDM/SDN) | Não reporta | 3,5 |
| **S17** | Jin et al. (2025) | Gemini 2.5 Pro; RoBERTa, GraphCodeBERT | LLM + grafo heterogêneo (HGT) | iTrust, SMOS, Dronology, Derby, Drools, Maven, Pig, Groovy, Seam, Infinispan | 48,5%–94,5% | 5,0 |

> **Estudos excluídos na leitura completa (5):** `S01` (CE1), `S02` (CE1), `S05` (CE1), `S06` (CE1 e CE2) e `S07` (CE2). As justificativas completas com páginas/seções estão registradas na planilha.

---

## Estrutura do Repositório

```text
.
├── figures-colab-code/
│   ├── figure1.py
│   └── figure2.py
├── README.md
├── articles.csv
├── protocolo-rsl.pdf
└── RSL - Qualidade de Software (LLMs e RAG).xlsx
```

- [`figures-colab-code/`](figures-colab-code/): scripts Python para gerar as figuras de resultados de F1 (`figure1.py`, saída `figura_f1.pdf`) e limitações (`figure2.py`, saída `figura_qp3.pdf`).
- [`README.md`](README.md): visão geral do estudo e dos artefatos.
- [`articles.csv`](articles.csv): registros bibliográficos com títulos, autores, resumos, DOI, palavras-chave e notas.
- [`protocolo-rsl.pdf`](protocolo-rsl.pdf): protocolo da revisão sistemática, incluindo as strings de busca.
- [`RSL - Qualidade de Software (LLMs e RAG).xlsx`](<RSL - Qualidade de Software (LLMs e RAG).xlsx>): planilha mestra com cinco abas:
  1. `1_Controle_PRISMA`: quantitativos por base de dados e funil de seleção PRISMA.
  2. `2_Divisao_17_Artigos`: metadados completos (ID, responsável, ano, título, autores, DOI/link e status) dos 17 estudos lidos na íntegra.
  3. `3_Avaliacao_Qualidade_QA`: pontuação detalhada em `QA1`–`QA5`, decisão final (`Incluir` / `Excluir`) e observações críticas.
  4. `4_Extracao_Dados_DE`: ficha completa de extração (`DE01`–`DE11`) com modelos, arquiteturas, granularidade, datasets, métricas, baselines, limitações, apoio à revisão de código e impacto na ISO/IEC 25010.
  5. `5_Legenda_Siglas`: legenda de questões de pesquisa (`QP1`–`QP4`), critérios (`CI`/`CE`), rubrica de qualidade (`QA`) e campos de extração (`DE`).
