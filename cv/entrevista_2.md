### 1. Sistemas Centrais: ERP vs. WMS

* **ERP (Enterprise Resource Planning):** É o cérebro financeiro e comercial da empresa. Regista faturas, compras, fichas de clientes, contabilidade e ordens de venda.
  * *Exemplos comuns em Portugal:* Primavera ERP, SAP, PHC, Microsoft Dynamics.
* **WMS (Warehouse Management System):** Controla a movimentação física dentro do armazém. Sabe exatamente em que corredor, estante e nível está a palete X. Gere as rotas dos operadores de empilhadores e o *picking* (recolha de artigos).
* **O Ponto de Integração:**
  * Quando entra uma venda no ERP, este gera uma **Ordem de Preparação** para o WMS.
  * Quando o WMS envia o produto, devolve a confirmação ao ERP para emitir a **Fatura e Guia de Transporte**.

---

### 2. Fluxo de Dados: APIs, Webhooks e JSON

Para os sistemas comunicarem, eles não acedem diretamente à base de dados uns dos outros. Usam **APIs**.

* **API REST:** Comunicação ativa (Pull). O teu script pergunta ao Shopify: *"Tens encomendas novas?"*. O Shopify responde com um ficheiro **JSON**.

* **Webhook:** Comunicação reativa (Push). Em vez de estares sempre a perguntar, o Shopify envia um sinal ao teu servidor no milissegundo em que uma encomenda é paga: *"Toma os dados desta encomenda"*.

* **JSON (JavaScript Object Notation):** O formato padrão de troca de dados.
  
  ```json
  {
    "id_encomenda": "100234",
    "cliente": "Costa Nova Retail",
    "itens": [
      { "sku": "CE-PLATE-01", "quantidade": 24 }
    ]
  }
  ```

---

### 3. Node.js para quem vem de Python

Como já conheces Python, a transição para Node.js (JavaScript no servidor) resume-se a diferenças de execução:

| Conceito                | Python                              | Node.js (JavaScript)                   |
|:----------------------- |:----------------------------------- |:-------------------------------------- |
| **Gestor de Pacotes**   | `pip`                               | `npm` ou `yarn`                        |
| **Execução**            | Síncrona/Bloqueante (linha a linha) | Assíncrona/Não-bloqueante (Event Loop) |
| **Bibliotecas de APIs** | `requests`                          | `axios` ou `fetch`                     |

* **Assincronismo (`async` / `await`):** Em integrações, fazes muitas chamadas de rede. O Node.js não espera que a API do Shopify responda para continuar a processar outros pedidos; corre em segundo plano.
  
  ```javascript
  // Exemplo de chamada API em Node.js
  async function obterEncomendas() {
    const resposta = await axios.get('https://api.shopify.com/...');
    console.log(resposta.data);
  }
  ```

---

### 4. SQL Aplicado a Integrações

Em contexto industrial, o SQL não serve apenas para ler dados (`SELECT`). É usado para garantir consistência.

* **Tabelas de Staging (Staging Tables):** Nunca escrevas dados externos (ex: encomendas da Amazon) diretamente nas tabelas de produção do ERP. Escreves primeiro numa tabela temporária de "limpeza" (Staging), validas se os SKUs existem, e só depois moves para as tabelas finais.
* **Transações (`BEGIN TRANSACTION` ... `COMMIT` / `ROLLBACK`):** Garante integridade. Se importares uma encomenda com 5 artigos e o 3.º falhar, a transação faz *rollback* de tudo. Evita encomendas incompletas no sistema.
* **Stored Procedures:** Blocos de código SQL guardados na base de dados do ERP para executar regras de negócio complexas de forma rápida.

---

### 5. Dados do Produto: PLM, PIM e DAM

Uma peça de cerâmica tem dezenas de propriedades. Para não gerir isto manualmente no ERP e no Shopify ao mesmo tempo, usam-se estes sistemas:

* **PLM (Product Lifecycle Management):** Fase de design e engenharia. Contém o desenho técnico da peça, a composição da pasta cerâmica e os tempos de cozedura nos fornos.
* **PIM (Product Information Management):** Tradução e marketing. Guarda o nome do prato em 5 línguas, a descrição comercial, peso e dimensões para expedição. Alimenta o Shopify.
* **DAM (Digital Asset Management):** Repositório central de imagens de alta resolução, vídeos e manuais em PDF.
