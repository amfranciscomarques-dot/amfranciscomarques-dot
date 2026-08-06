# Briefing de Entrevista — Costa Nova Industria (Estágio IT/Dados)

> Preparado em conjunto com a candidatura (2026-07-08). Não levar impresso — isto é
> para tu estudares antes da entrevista. Não entregar ao entrevistador.

---

## 1. O que sabes da empresa

Diz de cor, sem floreados:

- **Holding portuguesa de cerâmica utilitária**, sede em Vagos, várias marcas (Costa
  Nova é a principal). Produto premium, exportação forte (EUA, Europa).
- Operam em **produção + logística + comercial + e-commerce próprio (Shopify)** e
  vendem também em **Amazon**.
- **ERP + WMS + Shopify + Amazon** — arquitetura de sistemas multi-canal.
- Posicionamento sustentável / artesanal + tecnologia de ponta.
- Fonte: oferta de emprego (ISCAREERS, 2026-06-16) e site público (costanova.com).

**Pergunta provável:** *"Conheces a Costa Nova?"* — Resposta direta: "Conheço o
posicionamento de marca e sei que operam com ERP, WMS, Shopify e Amazon em paralelo,
o que é o cenário clássico de dados fragmentados entre canais — é exactamente o
tipo de problema que me interessa."

---

## 2. Como te descreverias em 60 segundos

> "Sou finalista de Finanças no ISCA-UA com três anos em chão de fábrica na Polinter
> · Grupo Polisport, onde trabalhei com robótica, qualidade e KPIs de produção.
> Mantenho no GitHub um motor de consolidação financeira full-stack — Next.js,
> TypeScript, Prisma, APIs REST — onde aprendi a modelar dados empresariais a sério.
> O que procuro aqui é a peça de integração num contexto industrial real: ERP,
> WMS, e-commerce, dados que precisam de chegar a quem decide. Trago a base técnica
> e o vocabulário de fábrica — para mim esta função junta os dois."

---

## 3. Perguntas prováveis e respostas curtas

### "Tens experiência com Node.js?"

- **Resposta honesta:** "Trabalhei com Node.js no contexto de Next.js — route handlers
  e APIs REST. Não tenho um serviço Node standalone em produção, mas o modelo é
  familiar. Aprendo depressa em produção."
- ⚠️ NÃO dizer "sim, claro" — isso vai-te apanhar quando pedirem exemplos.

### "E com Power BI?"

- "Power BI básico — fiz dashboards simples em Excel e estou a consolidar a
  formação em DAX. É uma das coisas que mais me interessa aprender neste estágio."

### "Mostra-nos um projeto teu que envolva integração de sistemas"

- Aponta para o **finance-global-model** (motor de consolidação multi-entidade):
  - Schema relacional (Prisma/SQLite) com eliminação intragrupo, IAS 21, cadeia fiscal.
  - APIs REST expõem o motor a várias equipas.
  - Validação automática via testes golden-value.
  - **Traduz para o contexto deles:** "Aqui o equivalente seria um schema relacional
    que consolida vendas Shopify, encomendas Amazon, movimentos WMS e ordens do ERP,
    exposto via API para dashboards e relatórios de gestão."

### "Como é que traduzes uma necessidade operacional numa solução técnica?"

- Conta uma história concreta da Polinter (Polisport):
  - *"Houve um caso em que os defeitos de pintura estavam a subir — Quality apanhou
    o padrão, falou comigo (estava em produção), reportei para gestão, ajustámos
    parâmetros da célula. Foi um loop curto entre chão de fábrica e decisão. É
    isso que quero fazer com tecnologia em vez de com conversa."*

### "Porque é que não acabaste Engenharia Eletrotécnica?"

- *"Três anos depois percebi que o que me movia era o lado de negócio e sistemas,
  não a eletrónica. Mudei para Finanças, mas mantive a base técnica viva — é
  exactamente o que esta função pede."*

### "Quanto tempo podes ficar?"

- Diz a verdade (que confirmámos: "estou disponível"). Acrescenta: "tenho o último
  semestre da licenciatura a terminar em janeiro 2027; consigo conciliar com um
  regime flexível se necessário. Para estágio curricular há protocolos próprios
  do ISCA-UA — alinhamos."

### "Qual é a tua expectativa salarial?"

- ⚠️ **NÃO respondas com um número.** Para estágio, é aceitável dizer: *"Para
  estágio, o mais importante é o que vou aprender. Estou aberto ao que estiver
  alinhado com o programa ISCAREERS e com a prática da empresa."* Se insistirem:
  pede a banda deles primeiro.

---

## 4. Armadilhas a evitar

- ❌ **Não inventar projetos / experiência.** Eles vão abrir o GitHub.
- ❌ **Não dizer "Node.js expert".** Sê honesto, é mais forte.
- ❌ **Não dizer que acabaste Engenharia.** Foi transição curricular.
- ❌ **Não falar de "Grestel" em nenhum contexto.** Em entrevista, se perguntarem
  sobre o modelo: "validei contra contas reais de um grupo industrial; o que está
  público é a versão template". Não dês nomes.
- ❌ **Não prometer full-time absoluto.** Confirma antes com a universidade.

---

## 5. Perguntas boas para fazeres tu a eles

Mostra que leste o anúncio e pensaste:

1. *"Que ERP usam hoje — SAP, Microsoft Dynamics, ou outro?"* (mostra que já pensaste
   no contexto técnico).
2. *"Qual é o foco principal do estágio: dashboards e reporting, ou integrações
   propriamente ditas?"* (mostra que queres perceber onde vais entrar).
3. *"Que tipo de decisões técnicas vou poder tomar sozinho, e onde vou trabalhar
   em conjunto com a equipa?"* (mostra que valorizas a autonomia descrita).
4. *"Há expectativa de continuação após o estágio, ou é puramente um estágio
   curricular?"* (só perguntar se te sentires confortável — sinaliza interesse
   real mas não pressiona).
5. *"Como é que o IT aqui se relaciona com produção — reuniões regulares, tickets,
   embedded nas equipas?"* (mostra interesse na colaboração descrita no anúncio).

---

## 6. Sinais de que correu bem / correu mal

**Bem:**

- Fizeram perguntas técnicas específicas (SQL, ERPs, integrações) — significa que
  te veem como candidato sério.
- Perguntaram sobre disponibilidade / datas — já estão a avaliar fit temporal.
- Mencionaram "voltar a falar" ou "próximo passo" — sinal claro de avanço.

**Mal:**

- Respostas vagas, sem perguntas técnicas — provavelmente ficaram com dúvidas sobre
  o fit técnico.
- Tentaram vendar-te um estágio "100% Power BI" sem programação — provavelmente
  perceberam que o perfil era outro.
- Silêncio longo depois da entrevista sem follow-up — provavelmente optaram por
  outro perfil.

---

## 7. Follow-up (se houver contacto)

- Agradece por email dentro de 24h. Curto: 3 linhas. Reafirma interesse e disponibilidade.
- Se não responderem em 7 dias úteis, um follow-up curto a perguntar se há algo
  que possas esclarecer.

================================================================================