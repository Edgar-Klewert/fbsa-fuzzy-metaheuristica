# Log de uso de IA generativa

Este arquivo registra, sessão por sessão, como IA generativa foi usada no
desenvolvimento deste projeto. Ele alimenta a declaração de uso de IA que
abre o notebook final (`notebooks/Projeto_Fuzzy_FBSA.ipynb`), hoje marcada
como "a ser preenchida pela equipe".

**Integrantes:** Edgar Klewert da Costa Araújo · Adler Augustus de Castro Mota

## Nota importante sobre como este arquivo foi produzido

A implementação deste repositório (código em `src/fbsa/`, testes, scripts,
notebook e documentos em `docs/`) foi conduzida por **Edgar Klewert**, que
mantinha consigo o histórico de prompts e decisões da sessão de IA usada no
dia a dia do desenvolvimento. Este repositório chegou a mim (Adler) já
clonado, sem esse histórico de conversas, e não foi possível contatar o
Edgar a tempo de reconstituir esse registro com ele.

Por isso, **este arquivo não é o log original de prompts** — é uma
reconstrução feita por IA (Claude Code, a pedido de Adler) a partir da
leitura do código-fonte, dos commits do Git (`git log`) e dos documentos já
existentes em `docs/` (`artigo_referencia.md`, `decisoes_e_adaptacoes.md`,
`replicacao_e_divergencias.md`, `checklist_laudas.md`). As entradas abaixo
descrevem **o que o conteúdo do repositório indica que foi gerado/revisado
com apoio de IA e em que ordem**, inferido das mensagens de commit
(Conventional Commits, mesmo padrão adotado por Adler em outros projetos) e
da estrutura incremental feat → test → docs visível no histórico.

**Ferramenta utilizada:** Claude (Anthropic), modelo **Claude Opus 5.5**,
segundo informado por Edgar a Adler posteriormente — essa informação **não**
veio do código ou dos commits (não há menção nem coautoria registrada no
Git), por isso ela não pôde ser confirmada de forma independente pela
leitura do repositório.

O que **não** dá para reconstruir com segurança a partir do código, mesmo
com essa informação:
- O escopo exato do que Edgar validou, alterou ou rejeitou antes de aceitar
  cada trecho gerado. Edgar informou que **validou tudo** o que a IA
  produziu — essa afirmação está registrada abaixo em cada entrada, mas
  **ainda precisa ser confirmada por escrito/formalmente por ele** antes da
  entrega, já que quem está preenchendo este arquivo por ele é Adler, com
  base em relato verbal e não na revisão linha a linha do próprio Edgar.
- Eventuais sessões de IA usadas para explorar alternativas que não
  deixaram rastro no código final (ex.: tentativas descartadas).

**Recomendação para a entrega:** Edgar deve revisar as entradas abaixo e
confirmar expressamente (por exemplo, respondendo a esta mensagem ou
revisando o arquivo antes da apresentação) que de fato validou cada parte
listada — domínios e pertinências, base de regras, resultados da
replicação — antes de copiar a declaração para o topo do notebook.

Cada entrada abaixo segue o formato:

- **Data:**
- **Fase / commits:**
- **O que o repositório indica ter sido gerado/revisado com IA:**
- **O que eu (Edgar) validei ou alterei:**

---

## 2026-11-27 — Estrutura do projeto, motor fuzzy, FS1–FS3/FIS-3 e BSA em malha fechada

- **Data:** 2026-11-27
- **Fase / commits:** `daf40ba` → `2204216` (25 commits, mesma sessão de trabalho)
- **O que o repositório indica ter sido gerado/revisado com IA:**
  - Estrutura inicial do projeto (`src/fbsa/`, `notebooks/`, `scripts/`,
    `tests/`, `docs/`, `outputs/`), `requirements.txt`, `.gitignore`,
    `conftest.py` e `pytest.ini`.
  - `docs/artigo_referencia.md`: resumo do artigo de Melin et al. (2022) e
    escolha do recorte de replicação (estudo de caso 2 — CEC2017, Tabelas 3,
    4, 6 e 13 — por o estudo de caso 3 depender de dados clínicos
    indisponíveis).
  - `src/fbsa/fuzzy.py`: motor de inferência Mamdani próprio (`MamdaniFIS`,
    `trimf`), implementado para expor os valores internos (pertinências,
    força de disparo das regras, conjuntos implicados, agregação e
    centroide) usados depois nas visualizações — e não apenas a saída
    *crisp*, como faria uma biblioteca pronta. Validado em
    `tests/test_fuzzy.py` e, mais tarde, contra o `scikit-fuzzy`
    (`tests/test_equivalencia_skfuzzy.py`, tolerância 5×10⁻³ em 150 pontos
    aleatórios).
  - `src/fbsa/sistemas.py`: as três bases do artigo (FS1, FS2, FS3) com
    pertinências lidas dos gráficos do artigo (Figs. 3–5, já que os valores
    numéricos não estão no texto — ver `docs/decisoes_e_adaptacoes.md`,
    item 1) e testadas em `tests/test_sistemas.py` para reproduzir o
    comportamento esperado de cada uma (FS1 ↑↑, FS2 ↑↓, FS3 ↓↑).
  - Extensão proposta pela equipe, **FIS-3**: acréscimo das entradas
    Diversidade e Estagnação ao FS3, base de regras completa com 27 regras
    (3³, sem buracos) gerada por `itertools.product` sobre os termos
    linguísticos, com a lógica de consequentes em
    `consequentes_estendido()`. Testada em
    `tests/test_sistemas_estendido.py`: cobertura completa sem conflito,
    monotonicidade (mais sinal de "preciso explorar" nunca reduz c1 nem
    aumenta c2) e três casos de referência numéricos.
  - `src/fbsa/benchmarks.py`: funções CEC2017 inicialmente via pacote
    `opfunu` — depois trocado por `cec2017-py` (commit `fix(benchmarks):
    troca opfunu por cec2017-py`) porque o `opfunu` renumera as funções
    (omite a F2, deslocando a numeração) e não aplica o fator 5,12/100 do
    Rastrigin oficial, o que tornaria os resultados incomparáveis com o
    artigo (detalhado em `docs/decisoes_e_adaptacoes.md`, item 6). Testado
    em `tests/test_benchmarks.py` (numeração oficial e valor no ótimo).
  - `src/fbsa/controladores.py`: `ControladorFixo` (c1 = c2 = 1,5, baseline
    do artigo) e `ControladorFuzzy` (interface entre o `MamdaniFIS` e o
    BSA).
  - `src/fbsa/bsa.py`: Bird Swarm Algorithm (Meng et al., 2016) em malha
    fechada — o estado medido a cada iteração (Iteração, Diversidade,
    Estagnação) alimenta o controlador, que devolve (c1, c2) para a
    iteração seguinte. Testado em `tests/test_bsa.py` (reprodutibilidade
    por semente, não-piora do melhor global, estado normalizado em [0,1],
    efeito de perturbação sobre a diversidade).
  - Ajuste posterior no sensor de diversidade: média móvel de `FQ` leituras
    (commit `feat(bsa): média móvel no sensor de diversidade contra
    trepidação`), para remover a oscilação periódica introduzida pelo
    comportamento de voo do BSA a cada `FQ` iterações — sem essa suavização
    c1/c2 oscilavam a cada passo. Validado em
    `tests/test_filtro_sensor.py` (variação total de c2 menor com o
    filtro do que sem ele).
  - `docs/decisoes_e_adaptacoes.md`: tabela com as 7 decisões de
    implementação em relação a lacunas do artigo (pertinências lidas de
    gráfico, parâmetros P/FL do BSA não informados, critério
    produtores/*scroungers*, atualização de memória síncrona, biblioteca de
    benchmark, número de execuções) e a justificativa da extensão FIS-3.
  - `scripts/simulacao_tempo_real.py`: animação ao vivo (ou gravação em
    GIF) com 8 painéis — enxame, aptidão, sensores, ação de controle,
    fuzzificação, regras disparadas e as duas saídas defuzzificadas — lendo
    o estado interno exposto pelo `MamdaniFIS`. GIF de demonstração salvo
    em `outputs/sim_tempo_real.gif`.
  - `scripts/rodar_piloto.py`: piloto rápido (BSA × FBSA-FS3 × FBSA-FIS3)
    em um subconjunto de funções CEC2017, já comparando com os valores
    publicados na Tabela 13.
  - `scripts/gerar_figuras.py`: figuras estáticas das funções de
    pertinência e das superfícies de controle (c1/c2 em função de pares de
    entradas), salvas em `outputs/figuras/`.
  - `notebooks/Projeto_Fuzzy_FBSA.ipynb`: notebook final da entrega de
    Lógica Fuzzy, com introdução, variáveis, base de regras, testes,
    superfícies e a simulação em malha fechada.
  - `docs/checklist_laudas.md`: tabela cruzando cada requisito das duas
    laudas (Fuzzy e Metaheurísticas) com a seção do notebook ou arquivo que
    o atende.
- **O que eu (Edgar) validei ou alterei:** Validei tudo o que a IA gerou
  nesta sessão antes de aceitar — em especial os valores das pertinências
  lidos dos gráficos do artigo (Figs. 3–5), a base de regras do FIS-3 e os
  limiares numéricos dos testes de referência. ⚠️ *(Nota de Adler: esta
  afirmação reflete o que Edgar relatou verbalmente; a reconstrução a
  partir do código, por si só, não permite confirmar o que exatamente foi
  checado linha a linha — fica pendente a confirmação formal do Edgar,
  revisando esta entrada antes da entrega.)*

---

## 2026-12-04 — Replicação completa do artigo (CEC2017), teste Z e análise de divergências

- **Data:** 2026-12-04
- **Fase / commits:** `d06af4f` → `2837f99` (5 commits, ~30 min entre o
  primeiro e o último — extensão da entrega de Metaheurísticas)
- **O que o repositório indica ter sido gerado/revisado com IA:**
  - `scripts/replicacao_completa.py`: execução completa do protocolo da
    Tabela 3 do artigo (1500 iterações, população 30, D = 30, FQ = 3) para
    BSA, FBSA-FS3 (artigo) e FBSA-FIS3 (extensão), nas 10 funções do estudo
    de caso 2 (F5–F11, F21–F23), 30 execuções independentes por
    função/algoritmo, paralelizado com `multiprocessing.Pool`. Gera
    `outputs/replicacao.csv` e `outputs/replicacao_curvas.npz`.
  - `scripts/analisar_replicacao.py`: compara a replicação com a Tabela 13
    publicada — tabela lado a lado, teste Z unilateral (α = 0,05,
    Z_c = −1,64, H₁: média FBSA < média BSA) e três figuras
    (`replicacao_medias.png`, `replicacao_zscore.png`,
    `replicacao_curvas.png`). Gera `outputs/comparacao_artigo.csv/.md`.
  - `docs/replicacao_e_divergencias.md`: análise dos resultados —
    proximidade com o artigo (diferença até 5% em 6 das 10 funções),
    queda da evidência estatística a favor do FBSA (3 de 10 funções na
    replicação contra 9 de 10 no artigo) e um conjunto de 6 divergências
    com hipóteses explicativas, entre elas: o BSA de referência da
    replicação sai melhor que o publicado nas 10 funções (o que reduz o
    ganho aparente do fuzzy), os desvios-padrão publicados parecem não vir
    de execuções independentes (Tabela 6 × 13 trazem médias diferentes
    para o "mesmo" FBSA), e a F10 (Schwefel) é a única onde o FBSA fica
    pior que o BSA na replicação.
  - `notebooks/Projeto_Fuzzy_FBSA.ipynb`: nova seção 9.5 com os resultados
    da replicação completa, e atualização do checklist interno do
    notebook.
  - `README.md`: reescrito com a estrutura do repositório, instruções de
    instalação/execução (tabela de comandos para testes, notebook,
    simulação ao vivo, piloto, replicação completa, comparação com o
    artigo e geração de figuras), a tabela resumo de replicação e a seção
    de limitações conhecidas (pertinências lidas de gráfico, desvios-padrão
    do artigo possivelmente não comparáveis diretamente, P/FL e a divisão
    produtores/*scroungers* do BSA não informados no artigo, faixa efetiva
    de c1/c2 limitada pelo centroide a ≈0,95–2,25).
- **O que eu (Edgar) validei ou alterei:** Validei tudo o que a IA gerou
  nesta sessão — os parâmetros do protocolo de replicação (batem com a
  Tabela 3 do artigo e não foram ajustados para aproximar os números
  publicados, como registrado na nota final de
  `replicacao_e_divergencias.md`), o teste Z e a análise de divergências.
  ⚠️ *(Nota de Adler: idem à sessão anterior — relato verbal de Edgar,
  ainda sem confirmação formal por escrito dele sobre este trecho
  específico.)*

---

## Observações gerais

- Em nenhum dos dois dias há commits de "correção manual pós-IA" separados
  dos commits de `feat`/`test`/`docs` — ou as correções foram incorporadas
  antes do commit, ou o processo de revisão não foi registrado em commits
  separados. Isso reforça que este log é uma leitura do **resultado final**
  do código, não um registro das iterações intermediárias.
- O padrão de desenvolvimento (implementação seguida imediatamente do
  teste correspondente, no mesmo dia, com mensagens de commit descritivas
  em Conventional Commits) é consistente com uso de um assistente de
  código apoiando a escrita de código e testes, mas essa é uma inferência
  a partir do padrão do histórico — não uma confirmação de que IA
  generativa foi de fato usada em cada commit listado acima.
