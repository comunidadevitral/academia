# PRODUCT.md — Estação 4: 4 · Serviço (Serviço & Gestão)

> **Documento Filho de:** `PRODUCT.md` (Academia Vitral)  
> **Comunidade Vitral — IPIB São José do Rio Preto**  
> **Rota:** `/estacoes/4-servico`  
> **Arquitetura-base:** Trilha Vitral v3.4 (Eixo 3: Enviar & Multiplicar)  
> **Fruto / Dimensão:** Mordomo na Casa / Coordenador — exercício prático da mordomia com limites saudáveis  
> **Pergunta-Chave:** *Como sirvo?*  
> **Acesso:** 100% aberto e público (sem login, sem controle de membros, sem banco de dados)

---

## 1. Propósito da Página

A página **`/estacoes/4-servico`** apresenta a frente prática de serviço e gestão da Comunidade Vitral. Ela organiza os **4 passos oficiais (as 4 frentes de serviço)** com a postura da **bacia e da toalha**, sempre protegendo limites saudáveis (*"Seu 'não' é legítimo; descanso é obediência"*), além da **Apostila do Facilitador** e do **Guia de Transição `4 → 5`**.

### Herança Inegociável do Produto Principal

* **Tema Café na Mesa:** Servir não é virar funcionário exausto da igreja; é cuidar da mesa posta para que outros encontrem alívio e descanso.
* **Identidade `@vitral_luz_suave`:**
  * Fundo papel creme (`#F6F2E9`), texto marrom café (`#3D3228`), superfícies `#FCFBF7` com borda `#E6DDD0`.
  * **Cor de Destaque da Estação 4 (Eixo 3 — Enviar & Multiplicar):** **Terracota (`#C97B53`)** com ícone linear de bacia e toalha.
  * Tipografia: `Montserrat` (títulos) e `Inter` (corpo e UI).
* **Regra de Ouro:** *"Trilha, não meta / fila indiana"*. Sem barra de progresso obrigatória, sem cobrança por desempenho, sem escalas punitivas e com permissão explícita para **pausa e retorno sem culpa**.

---

## 2. Formato de Consumo

Padrão híbrido leve (**Leitura de Resumo na Web + Download Direto em `/downloads/estacao-4/`**):

* **Na tela (Web):** Cards limpos por passo/frente exibindo número, título oficial, foco prático em 1–2 linhas e botão de download direto (`PDF`).
* **Nos arquivos locais (Cloudflare Pages):** Servidos diretamente de `/downloads/estacao-4/` com atributo `download` e nomenclatura previsível (ignorando quaisquer arquivos ou subpastas `old`).

---

## 3. Arquitetura Visual da Página (`/estacoes/4-servico`)

1. **Breadcrumb & Voltar:** `← Voltar para a Mesa Posta (/)` e atalho para `Estação 3 (3 · Raízes)`.
2. **Hero da Estação (Destaque Terracota `#C97B53`):**
   * Ícone linear de bacia e toalha.
   * Rótulo público em destaque: **`4 · Serviço`**
   * Rótulo técnico discreto: `Estação 4 — Serviço & Gestão · 4 frentes (4 passos)`
   * Pergunta-chave: *"Como sirvo?"*
   * Subtítulo acolhedor: *"Cuidando uns dos outros e da nossa cidade — com ritmo, limites saudáveis e alegria."*
   * Nota de limite saudável: *"Seu 'não' é legítimo; descanso é obediência."*
3. **Grid / Lista dos 4 Passos (As 4 Frentes de Serviço):** Cartões minimalistas em ordem de 1 a 4 (mobile: 1 coluna; desktop: 2 colunas), com destaque visual no **Passo 4** para os temas *Crianças como igreja hoje* e *Assembleias com maturidade*.
4. **Bloco "Os 4 Movimentos do Discipulado no Serviço":** Faixa leve com `Acolher → Formar → Enraizar → Enviar`.
5. **Bloco de Apoio para Facilitadores & Coordenação:** Cartão em tom creme diferenciado com:
   * Download da **Apostila do Facilitador — Estação 4**.
   * Download do **Guia de Transição — Estação 4 → Estação 5**.
6. **Conexão com `/recursos`:** Atalhos diretos para **Termômetro do Ritmo (Sinal Verde)**, **C.A.F.É.** e **G.A.P.I.S.**
7. **Navegação entre Estações (Saída Natural):**
   * *Anterior:* `← 3 · Raízes` (`/estacoes/3-raizes`)
   * *Próxima:* `5 · Cuidado →` (`/estacoes/5-cuidado`)
8. **Rodapé Institucional:** Assinatura *"ver `docs/project_guidelines_md_academia_vitral.md` (fonte única da frase)"* + `comunidadevitral.com.br`.

---

## 4. Mapeamento Oficial de Conteúdo e Downloads

| Nº | Frente / Título Oficial | Foco / Resumo na Tela | Arquivo Sugerido (`/downloads/estacao-4/`) |
| :-: | :--- | :--- | :--- |
| **1** | Acolhimento | Primeira impressão, café, escuta ativa e recepção de visitantes (garantir a mesa posta). | `estacao-4-passo-01.pdf` |
| **2** | Logística | Organização do salão, som, equipamentos e suporte operacional que permite aos outros descansar. | `estacao-4-passo-02.pdf` |
| **3** | Experiência | Música, arte, comunicação visual e ambiente litúrgico alinhados à simplicidade e à beleza. | `estacao-4-passo-03.pdf` |
| **4** | Ensino, Membresia e Governança na IPIB | Apoio à formação, Diaconia e Conselho — incluindo **Crianças como igreja hoje** (Vitral Kids) e **Assembleias com maturidade** (unidade e bem comum). | `estacao-4-passo-04.pdf` |

### Materiais Complementares (Fora da contagem dos 4 passos)

* **Apostila do Facilitador — Estação 4:** `estacao-4-apostila-facilitador.pdf`
* **Guia de Transição (`4 → 5`):** `guia-transicao-4-para-5.pdf` — ponte suave de *Serviço & Gestão* para *Multiplicação & Envio*.

> **Regra de Higiene:** Ignorar completamente quaisquer arquivos ou subpastas contendo `old`.

---

## 5. Critérios de Aceite Binários (Validação do Agente)

Antes de considerar `/estacoes/4-servico` concluída, o agente deve responder **SIM** para todos os itens abaixo:

1. **Rota correta:** A página responde em `/estacoes/4-servico`? `[SIM / NÃO]`
2. **Acesso aberto:** A página funciona 100% sem login, senha, cadastro ou controle de membros? `[SIM / NÃO]`
3. **Tema e Paleta:** O fundo creme papel (`#F6F2E9`), texto marrom café (`#3D3228`) e destaque em Terracota (`#C97B53`) estão aplicados? `[SIM / NÃO]`
4. **Regra de Ouro:** Não há barra de progresso obrigatória, gamificação, placar de serviço ou trava sequencial entre frentes? `[SIM / NÃO]`
5. **Nomenclatura dupla:** O rótulo público (`4 · Serviço`) e o técnico (`Estação 4 — Serviço & Gestão`) estão ambos visíveis e claros? `[SIM / NÃO]`
6. **Integridade das 4 frentes:** Os 4 passos oficiais (Acolhimento, Logística, Experiência e Ensino, Membresia e Governança na IPIB) estão listados com links para `/downloads/estacao-4/`? `[SIM / NÃO]`
7. **Reforço IPIB no Passo 4:** A menção prática a **Crianças como igreja hoje** e **Assembleias com maturidade** está presente na descrição do Passo 4? `[SIM / NÃO]`
8. **Materiais de apoio:** A **Apostila do Facilitador** e o **Guia de Transição `4 → 5`** possuem cards e links de download dedicados? `[SIM / NÃO]`
9. **Higiene de arquivos:** Nenhum arquivo ou pasta `old` foi referenciado ou exposto na interface? `[SIM / NÃO]`
10. **Navegação entre estações:** Existem links claros para voltar à **Estação 3** (`/estacoes/3-raizes`) e avançar para a **Estação 5** (`/estacoes/5-cuidado`)? `[SIM / NÃO]`
11. **Responsividade mobile-first:** Todos os cards, botões de download e textos têm boa leitura e espaçamento no celular? `[SIM / NÃO]`