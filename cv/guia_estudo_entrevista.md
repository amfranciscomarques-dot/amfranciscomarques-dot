# Guia de Estudo — Entrevista Grupo Costa Nova (Análise de Sistemas & Processos)

Este guia junta os três documentos numa lista organizada do que estudar, por ordem de prioridade. Não repete a estratégia de discurso — foca-se nos **conteúdos** que precisas de dominar.

---

## 1. Empresa (30 min de leitura)

- **Grupo Costa Nova**: faturação ~45M€, sede em Vagos (Aveiro), 4 unidades fabris, 3 unidades logísticas, +1.100 colaboradores, presença em 75 países, forte peso de exportação.
- **Grestel**: principal empresa industrial do grupo; produção artesanal + tecnologia + escala internacional + sustentabilidade.
- **Diferenciadores de inovação**: pioneira europeia em cozedura industrial a hidrogénio; projeto **ECÓGRES 4.0** (referência mundial em sustentabilidade cerâmica).
- **Revê o teu próprio projeto sobre a Grestel** — tem um resumo de 30 segundos pronto (objetivo, fontes, indicadores, conclusões, limitações).

## 2. O que a vaga realmente é

Não é um cargo de programador puro. É uma ponte entre tecnologia e negócio:
- Trabalhar com produção, logística e comercial.
- Manter integrações **ERP ↔ WMS ↔ Shopify ↔ Amazon**.
- Automatizar fluxos de dados e construir dashboards em **Power BI**.
- Participar em projetos de melhoria contínua / transformação digital.

---

## 3. Conteúdo técnico a rever (núcleo do guia)

### 3.1 Sistemas centrais: ERP vs WMS
| Sistema | Função | Exemplos |
|---|---|---|
| **ERP** | Cérebro financeiro/comercial: faturas, compras, clientes, contabilidade, vendas | Primavera, SAP, PHC, Dynamics |
| **WMS** | Gestão física do armazém: localização de paletes, rotas de picking | — |

**Ponto de integração a saber explicar:** venda no ERP → gera Ordem de Preparação no WMS → WMS confirma expedição → ERP emite Fatura e Guia de Transporte.

### 3.2 Dados de produto: PLM, PIM, DAM
- **PLM**: design/engenharia (desenho técnico, composição da pasta cerâmica, tempos de cozedura).
- **PIM**: tradução e marketing (nome em várias línguas, descrição comercial, peso/dimensões) — alimenta o Shopify.
- **DAM**: repositório de imagens, vídeos, manuais em PDF.

### 3.3 Integrações e APIs
Revê e sê capaz de explicar sem hesitar:
- API REST (pull) vs Webhook (push) — sabe dar o exemplo Shopify → JSON.
- Métodos HTTP: `GET`, `POST`, `PUT/PATCH`, `DELETE`.
- Códigos HTTP principais.
- JSON como formato de troca de dados.
- Autenticação por token/API key.
- Paginação, rate limits.
- **Idempotência / evitar duplicados**.
- Logs, retries, tratamento de falhas.
- Ambientes de teste vs produção.
- Conceito de **"sistema mestre"** de cada dado (ex.: ERP é fonte do stock, Shopify é origem da encomenda).

**Pergunta-tipo a treinar:** "Como integrarias um ERP com a Shopify?" → resposta em 4 passos: (1) definir que dados circulam, (2) definir sistema mestre por tipo de dado, (3) mapear campos/validações/exceções, (4) evitar duplicações + logs + teste controlado antes de produção.

### 3.4 SQL
Comandos a dominar: `SELECT`, `FROM`, `WHERE`, `ORDER BY`, `GROUP BY`, `HAVING`, `INNER JOIN`, `LEFT JOIN`, `CASE WHEN`, `COUNT`, `SUM`, `AVG`, `DISTINCT`.

Conceitos: chave primária/estrangeira, relação entre tabelas, nulos, duplicados, agregações, subqueries, CTEs, noção conceptual de funções de janela.

Aplicado a integrações:
- **Staging tables**: nunca escrever dados externos (ex. Amazon) diretamente nas tabelas de produção do ERP — passar primeiro por uma tabela de limpeza/validação.
- **Transações** (`BEGIN TRANSACTION` / `COMMIT` / `ROLLBACK`) — garantem que uma encomenda não fica incompleta se um item falhar.
- **Stored procedures** — regras de negócio guardadas na base de dados.

**Exercício mental a preparar:** com tabelas `orders`, `order_lines`, `products`, `customers`, `stock`, `shipments`, sabe explicar como obterias: vendas por cliente, produtos mais vendidos, encomendas por expedir, tempo médio de expedição, stock abaixo do mínimo, vendas mensais por mercado.

### 3.5 Node.js (partindo de Python)
| Conceito | Python | Node.js |
|---|---|---|
| Gestor de pacotes | `pip` | `npm`/`yarn` |
| Execução | síncrona | assíncrona (event loop) |
| Chamadas API | `requests` | `axios`/`fetch` |

- Rever `async`/`await` e Promises.
- Leitura/transformação de JSON, variáveis de ambiente, ligação a base de dados, gestão de erros.
- **Postura honesta a treinar:** admite que tens mais prática em Python, mas que compreendes a lógica e estás a reforçar Node.js — não finjas domínio.

### 3.6 Power BI
- Como importar dados / Power Query.
- Relações entre tabelas, modelo em estrela.
- Medidas vs colunas calculadas, noções de DAX.
- Atualização dos dados, filtros e segmentações.
- Como validar se um dashboard está correto.
- Ter pronto **um exemplo concreto** de dashboard já feito (mesmo académico).

### 3.7 O que é um "agente workflow"
Explicação simples + exemplo prático (ex.: automatizar criação de relatórios ou sincronização entre sistemas). Apresenta como ferramenta, não como identidade — liga sempre a qualidade dos dados e validação dos resultados.

---

## 4. Perguntas técnicas prováveis (treina a resposta em voz alta)

1. "Fala da tua experiência com SQL e Power BI." → descrever um projeto concreto.
2. "Como integrarias um ERP com a Shopify?" → ver secção 3.3.
3. "O que é um agente workflow?" → ver secção 3.7.
4. "Que dashboard criarias para produção/logística?" → ter 3-4 métricas prontas para cada área (produção: taxa de rejeição, tempo de paragem, OEE; logística: encomendas pendentes, tempo até expedição, ruturas de stock) + a ressalva de que o dashboard deve servir uma decisão, não só mostrar dados.
5. "Como abordarias a automatização de um processo?" → sequência: observar → mapear intervenientes/sistemas → medir tempo/erros/impacto → confirmar regras com utilizadores → validar dados → definir solução mínima → testar em pequeno → logs → monitorizar.

## 5. Perguntas comportamentais (formato STAR)

- Exemplo de comunicação entre áreas diferentes (produção vs gestão) — usa a Polinter.
- Exemplo de problema industrial identificado — estrutura Situação/Tarefa/Ação/Resultado, sem inventar números.
- Como lidas com pressão/prazos — trabalhador-estudante + restauração.

## 6. Perguntas a fazer no final (escolhe 3–4)

- Maiores desafios atuais na integração ERP/WMS/Shopify/Amazon.
- Como a equipa de IT se organiza durante a transformação digital.
- Exemplo de projeto de melhoria contínua e o seu impacto.
- ERP/WMS atualmente usados; integrações internas vs parceiros externos.

---

## 7. Plano de estudo (checklist)

**2–3 dias antes**
- [ ] Rever secção 1 (empresa) e o teu projeto sobre a Grestel
- [ ] Rever SQL (3.4) e APIs (3.3)
- [ ] Rever ERP/WMS/PLM/PIM/DAM (3.1–3.2)
- [ ] Escolher e testar um projeto do GitHub para mostrar
- [ ] Preparar 3 histórias em formato STAR
- [ ] Treinar a apresentação pessoal (60–90s)

**Véspera**
- [ ] Confirmar local/hora
- [ ] Rever Node.js (3.5) e Power BI (3.6) por alto
- [ ] Preparar 4 perguntas para fazer (secção 6)
- [ ] Dormir bem — não tentar aprender Node.js todo numa noite

**Erros a evitar**
- Não dizer que "dominas" algo em que tens pouca prática — usa "tenho bases sólidas em..." / "estou a aprofundar...".
- Não centrar tudo em IA — apresenta como ferramenta.
- Não criticar diretamente processos anteriores da Polinter.
