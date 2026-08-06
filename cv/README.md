# CV & Portfólio — Plano e Estado Atual

> **Documento de handoff.** Serve de contexto para qualquer agente de IA (ou para o próprio António) continuar o trabalho de candidatura sem reler conversas. Mantém-no atualizado.
>
> Última atualização: **2026-07-08** (candidatura Costa Nova IT/Dados — pacote completo entregue)

---

## 1. Objetivo (DECIDIDO)

- **Alvo principal:** Controller / FP&A / Finanças Corporativas.
- **Mercado:** Portugal (principal). **Remoto** é o objetivo de médio prazo — controller 100% remoto é raro em PT (costuma ser híbrido); rampa de acesso = entrar (mesmo híbrido) → provar valor com automação → FP&A/analista em empresa tech/SaaS (remote-friendly) ou FP&A internacional remoto com track record.
- **Entregável imediato:** **UM** CV consolidado "tech-finance" focado em Controller/FP&A (não 5 versões a apontar baixo). Versão **PT** (principal) + versão **EN** (FP&A remoto/internacional).

---

## 2. Estratégia central (a regra de ouro)

**Nunca meter no CV um projeto que não se consegue defender num quadro branco em entrevista.**

- **Liderar com os 2 projetos que o António domina e defende:**
  1. **`finance-global-model`** — âncora de Controlling/FP&A. Consolidação multi-entidade, **regras fiscais reais PT (IRC, derrama municipal/estadual, tributação autónoma, SIFIDE/RFAI)**, NPV/IRR, full-stack (Next.js/Prisma). Usa **figuras reais da Grestel 2024** → trabalho real de departamento financeiro.
  2. **`cross-rates`** — segundo projeto, prova de **rigor quantitativo + Python a sério**. Microestrutura FX (bid/ask), CIP, arbitragem triangular, `Decimal`, `mypy --strict`, validado contra manuais (Madura, Shapiro, Eun & Resnick). Mantém viva a porta quant/remoto sem diluir a candidatura a controller.
- **Os restantes projetos NÃO são reclamados no CV.** Foram construídos com forte assistência de IA e ainda não estão dominados. Ficam públicos no GitHub (mostram volume/atividade), mas não entram como linhas do CV até serem estudados a fundo.
- **Mensagem-âncora:** *"Não sou só mais um licenciado em finanças — sou um que constrói as ferramentas (consolidação, motores fiscais, dashboards, automação). O controller/FP&A que automatiza em vez de viver no Excel manual."*
- **Diferenciador real:** finanças **+** capacidade de dirigir IA para entregar software testado e documentado (AI-assisted engineering). Posicionar, não esconder.

---

## 3. Inventário do portfólio (Desktop)

Todos os repos estão em `github.com/amfranciscomarques-dot`. Os outros continuam **PRIVADOS com descrição vazia**, mas os **2 âncora já estão PÚBLICOS** (2026-06-20): `finance-global-model` e `cross-rates`, com descrição e topics de finanças/quant.

### Defensáveis AGORA → usar no CV
| Projeto | Ângulo |
|---|---|
| **finance-global-model** | Consolidação + fiscalidade PT + full-stack. Âncora Controller/FP&A. |
| **cross-rates** | FX/quant rigoroso, Python tipado e testado. Prova de profundidade técnica. |

> **⚠️ Dados / privacidade (decidido 2026-06-20):** o repo **público** do `finance-global-model` já **não usa dados da Grestel**. A versão Grestel (figuras reais 2024 + projeto de investimento "M6 Hub") era arriscada de publicar (nome real + material de aspeto interno), por isso foi **substituída por uma empresa fictícia, o "Meridian Group"** (mock data, números redondos, tudo reconcilia ao cêntimo, testes golden a fixar os valores). O histórico do git foi **recriado limpo** (um só commit; sem a base `.db` semeada que estava no commit inicial). **Em entrevista:** podes contar que construíste e validaste o modelo contra as contas reais de um grupo, sem expor pormenores confidenciais; o que está no GitHub é a versão template. A versão Grestel fica **só local/privada**.

### Fortes, mas ESTUDAR antes de reclamar (promover 1 de cada vez; próximo sugerido: `options-vol-surface`)
- `options-vol-surface` — Black-Scholes de raiz, vol implícita ~1bp vs Deribit, superfície 3D, FastAPI+Next.js, 252 testes/87%.
- `fixed-income-alm` — yield curves, duration/convexity, imunização, CVXPY, 89% coverage, Docker, CI.
- `finance-agentic-workflow` — workflow agêntico LangGraph + Claude (equity research). Prova de "AI agentic coding".
- `stat-arb-scanner` — cointegração, ADF, Engle-Granger, mean reversion.
- `world-cup-sim` — Monte Carlo, Poisson, Kelly, odds Polymarket.
- `poly-smc-bot` — engine de trading, backtest walk-forward, filtro RL, controlos de risco (enquadrar como *research*).

### Menores / opcionais
- `my-ledger` (TUI finanças pessoais), `rogue-finance` (roguelike financeiro educativo).

### EXCLUIR
- `credit-risk-api` — ⚠️ só README, **sem código**.
- `terraria-clone`, `vibing-in-orbit` (jogos), `kokoro-tts`, `whisper-tts`, `simple-audio` (áudio), `indoor-farm-inv`, `logic-benchmark` (off-topic), `odysseus-dev` (impressionante mas noutra conta e com vibe de brincadeira; só para vaga SWE generalista, reformulado).

---

## 4. Estado dos CVs existentes (pasta `cv\`)

> **Arquivados (2026-06-21):** os 5 CVs legacy abaixo foram movidos para a subpasta **`archive\`** (estão superados pelos CVs consolidados). A pasta principal só tem agora os ficheiros ativos.

### 4.1 Família ativa (4 CVs em Markdown + HTML/DOCX)

| Track | Ficheiro Markdown | Ficheiros HTML/DOCX | Alvo primário |
|---|---|---|---|
| **Controller / FP&A** | `CV_Controller_FPA.md` | `CV_Antonio_Marques_Controller_PT.{html,docx}` | Controller, FP&A, Analista Financeiro, Reporting |
| **Operations & Data Analyst** | `CV_Operations_Data_Analyst.md` | `CV_Antonio_Marques_Operations_PT.{html,docx}` | Business/Data Analyst, Análise de Operações, Planeamento |
| **IT / Integração / Dados** | `CV_IT_Dados_Integracao.md` | `CV_Antonio_Marques_CostaNova.docx` | IT/Sistemas, Integração de Dados, ETL, ERP/WMS |
| **Geral / Operacional (Salário Mínimo)** | `CV_Geral_Ordenado_Minimo.md` | — | Armazém, Logística, Operador Frequência/Produção, Retail |

#### Regra de ouro: quando usar cada um
- **Anúncio pede "Controller", "FP&A", "Analista financeiro", "Reporting", "Planeamento financeiro"**, ou a empresa é fintech/SaaS/banca/consultoria → **Controller/FP&A** (a mensagem "construo as ferramentas" ganha).
- **Anúncio pede "Operations Analyst", "Business/Data Analyst", "Planeamento", "MS Dynamics/SAP", "MS Excel + Power BI"**, ou a vaga é em **indústria/retalho/serviços** e o que pedem é "licenciado em finanças que saiba Excel e queira aprender SAP" → **Operations · Dados · Análise Financeira** (a experiência Polinter é a âncora).
- **Em dúvida** → Operations (cobre mais mercado sem sacrificar a mensagem).

#### Diferenças chave entre os dois CVs (intencionais)
- **Headline:** "Controlling & FP&A" vs "Operações · Dados e Análise Financeira".
- **Perfil:** "Construo as próprias ferramentas de consolidação" vs "Base operacional-industrial + dados em chão de fábrica + finanças".
- **Competências (ordem):** topo Controller = Consolidação / Fiscalidade PT / NPV; topo Operations = Excel/Power BI / Análise de processos / Power BI / Excel avançado / Python/SQL.
- **Projetos em destaque:** Controller aponta 2 (`finance-global-model` + `cross-rates`); Operations aponta 1 (`finance-global-model`) e remete para "outros projetos no GitHub" — não vale a pena reclamar profundidade FX/quant para esta faixa.
- **Experiência Polinter:** Controller suaviza para "otimização de processos / ponte entre técnicos e gestão"; Operations dá os nomes dos clientes (KTM/Husqvarna/GASGAS) e os métodos (5 Whys, Ishikawa, KPIs de produção, OEE) porque aí a credibilidade operacional **é** o produto.
- **Disponibilidade:** Operations declara explicitamente "remoto, híbrido ou presencial; geograficamente móvel" (mais flexibilidade que o Controller, que aponta maioritariamente híbrido/remoto).
- **Foto + DOB:** mantidas em PT (regra antiga: aceitável em PT; tirar para internacional). A versão EN do Operations, à semelhança da EN Controller, também não traz foto/DOB.

### 4.2 Arquivados (`archive\`)

Todos apontam **demasiado baixo** e **não mostram o portfólio técnico**:
- `ANTÓNIO MANUEL FRANCISCO MARQUES.pdf` — EN, "Junior Controller / Operational Finance", **conclusão 2027**.
- `CV_Antonio_Feelgo.pdf` / `CV_Antonio_Marques_Feelgo.pdf` — PT, gig de "Shopper" (Feelgo, entregas).
- `CV_Antonio_Marques_Compras.pdf` — PT, "Gestão de Compras".
- `CV_Antonio_Marques_PT_v2.pdf` — PT, "Experiência em Ambiente Industrial", **conclusão 2026**.

**Problemas já resolvidos nos CVs atuais:** sem secção de projetos (resolvido); ✅ **data de conclusão → janeiro de 2027** (faltam 2 UC no 1.º semestre; ⚠️ o campo de Formação do LinkedIn ainda diz 2026 e precisa de correção); ℹ️ **empregador: Polinter é a empresa do Grupo Polisport** (Oliveira de Azeméis) — ambos corretos; no CV fica "Polinter · Grupo Polisport". O LinkedIn lista a experiência sob "Polisport Group"; nível de inglês ora C1 ora C1/C2 (normalizar para **C1, CEFR**; LinkedIn diz "Nível avançado"); foto + data de nascimento presentes (manter em PT é aceitável; **tirar para candidaturas internacionais**).

---

## 5. Plano do LinkedIn (António trata — calibrado para Controller/FP&A)

- **Headline:** `Controlling & FP&A | Finanças + Python | Construo modelos de consolidação, dashboards e automação | À procura de remoto/híbrido`
- **Skills (motor do "sift" dos recrutadores), topo:** `Financial Analysis` · `Management Accounting` · `Consolidation` · `FP&A` · `Python` · `Financial Modeling` · `Power BI` · `Excel`.
- **Featured:** fixar `finance-global-model` (1º, com screenshot do dashboard) e `cross-rates` (2º).
- **Open to Work:** cargos *Controller, Financial Analyst, FP&A Analyst, Management Controller*; localização **Portugal + Remote**.
- **Experiência:** adicionar entrada "Financial Software Projects — Independent · 2025–Present"; reenquadrar Polinter como *systems thinking / process optimization / data* (não "manutenção de robôs"); encolher OXALÁ.
- **Higiene:** banner simples ("Finance × Code" ou screenshot de dashboard); URL `/in/antoniomfm` já personalizado.
- **✅ LinkedIn ATUALIZADO ao vivo (Chrome MCP, 2026-06-20):**
  - **Headline:** ✅ alterada para `Controlo de gestão e FP&A | Finanças + Python | Faço modelos de consolidação, dashboards e automação | Remoto ou híbrido`.
  - **Sobre:** ✅ reescrito em PT, simples/humano e sem palha (começa em "Estou a terminar a licenciatura em Finanças no ISCA-UA..."). NÃO menciona a data de conclusão, por opção do António. ✅ **Bloco EN acrescentado no fim** (2026-06-20, Chrome MCP) para alcance internacional/remoto — começa em "English / Finance student focused on management control and FP&A...", também sem data de conclusão. Total ~1.204/2.600 caracteres.
  - **Skills:** ✅ 31 no total. Adicionadas (rótulos padronizados PT/EN): Financial Planning and Analysis, Modelagem financeira, Python, Microsoft Power BI, Microsoft Excel, Consolidação, Contabilidade gerencial. Topo do perfil mostra agora finanças (Contabilidade gerencial, Consolidação). NB: o LinkedIn já não permite reordenar skills à mão (ordem por relevância/recomendações).
  - **Campo Formação (datas):** ✅ corrigido para **2022–2027**.
  - **Open to Work:** já estava ATIVO ("Disponível para") ✓.
  - **Featured:** ⏳ ainda inexistente → fixar `finance-global-model` (1.º) + `cross-rates` (2.º) **depois de tornar os repos públicos**.
  - **Banner:** já tem imagem temática robótica+finanças (ok). **Foto:** presente. **59 ligações · 0 publicações.**
  - **Contacto no perfil:** amfranciscomarques@gmail.com (sem telefone listado).
- Nota técnica: via Chrome MCP (extensão Claude in Chrome) o perfil **é** legível autenticado; sem a extensão, ferramentas normais batem em HTTP 999. Para arquivo, dá também para exportar **Save to PDF** para esta pasta `cv\`.

---

## 6. Dados de base (factos verificados)

- **Nome:** António Manuel Francisco Marques
- **Contacto:** amfranciscomarques@gmail.com · +351 914 203 997 · Aveiro, Portugal
- **LinkedIn:** linkedin.com/in/antoniomfm/ · **GitHub:** github.com/amfranciscomarques-dot
- **Nascimento:** 04/06/1996 · **Carta:** Categoria B (viatura própria)
- **Educação:** Licenciatura em Finanças (Pós-Laboral), ISCA – Universidade de Aveiro, 2022–presente (**conclusão prevista: janeiro de 2027** — faltam 2 UC no 1.º semestre). Antes: Eng.ª Eletrónica e de Sistemas, UA (mudou para Finanças). 12.º Ciências e Tecnologias, Agr. Escolas do Búzio, Vale de Cambra (2013–2014), média 15 (Inglês 17, Física 17, Ed. Física 17).
- **Experiência:** **Polinter · Grupo Polisport** (Oliveira de Azeméis, Aveiro; tempo integral, no local) — Téc. Robótica (2024–2025) e Op. Controlo de Qualidade (2022–2024), clientes KTM/Husqvarna/GASGAS. OXALÁ — restauração/outsourcing, Ovar (2018–2022). Restauração sazonal — "Vários Restaurantes e Quintas" (2013–2018). Trabalhador-estudante, autofinanciado. *(NOTA: Polinter é a empresa do Grupo Polisport — ambos corretos; LinkedIn lista a experiência sob "Polisport Group". Confirmado em 2026-06-20.)*
- **Idiomas:** Português (nativo), Inglês (C1).
- **Perfil:** INTP + ADHD — rende em sistemas/problemas abstratos, autonomia e variedade; mau fit para back-office repetitivo.
- **Skills declaradas:** Excel avançado, Power BI, Python (pandas, numpy), controlo de gestão/orçamentos, análise custo-benefício, otimização de processos.
- **Skills demonstradas nos projetos:** Python (pandas/numpy/scipy), FastAPI, Next.js/TypeScript, Prisma/SQLite, CVXPY, statsmodels, pytest, Docker, Git, CI, LangGraph/LLM agents, Streamlit, Textual.

---

## 7. Próximos passos (checklist)

- [x] **Escrever CV consolidado PT** (Controller/FP&A; só `finance-global-model` + `cross-rates`) → `CV_Antonio_Marques_Controller_PT.html` (gerar PDF: abrir no browser → Ctrl+P → Guardar como PDF).
- [x] **Escrever CV Operations PT/EN** (ângulo Operações + Dados + Análise Financeira, com Polinter em primeiro plano) → `CV_Antonio_Marques_Operations_PT.{html,docx}` + `_EN.{html,docx}` (2026-07-08).
- [x] **Candidatura Costa Nova (Estágio IT/Dados)** — pacote completo entregue 2026-07-08: CV + carta + email + briefing. Re-aproveita `finance-global-model` (motor de consolidação full-stack) como exemplo de integração real; menção honesta de Node.js como "a partir do trabalho com Next.js/APIs REST"; **sem qualquer referência a "Grestel"** (a versão pública no GitHub usa empresa fictícia Meridian Group).

### Ações pendentes (decisão do António antes de enviar)
- [ ] **Confirmar regime do estágio** com ISCA-UA: curricular (exige protocolo) ou profissional/extracurricular.
- [ ] Substituir o email em `Email_para_recrutamento.txt` pelo envio real a partir do Gmail (não enviar a partir deste ficheiro).
- [ ] Se houver resposta / entrevista: usar `briefing_entrevista_costa_nova.md` como preparação. Em entrevista, se perguntarem sobre o modelo de consolidação: "validei contra contas reais de um grupo industrial; o que está no GitHub é a versão template". Nunca dar o nome Grestel.
- [x] Escrever versão **EN** (sem foto/DOB; conclusão janeiro 2027) → `CV_Antonio_Marques_Controller_EN.html` (espelha o PT; gerar PDF: abrir no browser → Ctrl+P → Guardar como PDF). Sem em dashes no corpo (evitar AI tells).
- [x] **Tornar públicos** `finance-global-model` + `cross-rates`. **FEITO (2026-06-20):**
  - `finance-global-model`: ✅ Grestel removida → empresa fictícia **Meridian Group**; ✅ histórico limpo; ✅ logo on-brand a substituir o favicon do scaffold + metadata z.ai removida (commit `086cdfc`, em `origin/main`); ✅ verificação de segurança passou (sem `.env`/`.db`/segredos rastreados, zero refs Grestel, SDK z-ai lê a key do ambiente). **PÚBLICO**, com descrição + topics. Branch `master` redundante apagado (resta só `main`).
  - `cross-rates`: ✅ limpo, em sync com `origin/main`. **PÚBLICO**, com descrição + topics. (Mantida a feature de IA / `z-ai-web-dev-sdk` por decisão do António — sem key no Vercel a feature "AI Insights" dá erro, é esperado.)
  - ✅ **README do perfil GitHub publicado**: repo `amfranciscomarques-dot/amfranciscomarques-dot` criado (público), com os 2 projetos em Featured e contacto `amfranciscomarques@gmail.com` + LinkedIn.
- [ ] **Featured no LinkedIn** (agora desbloqueado, repos públicos) → fixar `finance-global-model` (1.º) + `cross-rates` (2.º). Ação do António no LinkedIn.
- [x] **Confirmar ano de conclusão** da licenciatura → **janeiro de 2027** (fixado no CV consolidado; ⚠️ falta corrigir o campo Formação do LinkedIn, que ainda diz 2026).
- [x] LinkedIn: Sobre (PT + bloco EN) + Headline + skills + data de Formação (2027) aplicados ao vivo (2026-06-20). **Falta:** Featured (após repos públicos).
- [ ] Estudar a fundo `options-vol-surface` (método: reescrever a metodologia por palavras próprias → re-derivar a matemática à mão → modificar/adicionar feature → escrever notebook/post) e promovê-lo ao CV quando defensável.
