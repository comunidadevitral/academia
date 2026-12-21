# PRODUCT.md — Estação 2: 2 · Caminhada (Praticando o Caminho)

> **Documento Filho de:** `PRODUCT.md` (Academia Vitral)  
> **Comunidade Vitral — IPIB São José do Rio Preto**  
> **Rota:** `/estacoes/2-caminhada`  
> **Arquitetura-base:** Trilha Vitral v3.4 (Eixo 2: Formar & Enraizar)  
> **Fruto / Dimensão:** Servo (Fazer) — postura do coração, disponibilidade, bacia e toalha  
> **Pergunta-Chave:** *Como vivo?*  
> **Acesso:** 100% aberto e público (sem login, sem controle de membros, sem banco de dados)

## 1. Propósito da Página

A página **`/estacoes/2-caminhada`** apresenta a jornada prática de ritmos e hábitos de Jesus na Academia Vitral, baseada na obra *Praticando o Caminho* (John Mark Comer). Ela organiza os **17 passos oficiais** divididos em **2 etapas** (Fundação e As 9 Práticas), além da **Apostila do Facilitador**, do **Guia de Transição Etapa 1 → Etapa 2** e do **Guia de Transição `2 → 3`**.

### Herança Inegociável do Produto Principal

* **Tema Café na Mesa:** Sensação de hospitalidade, conversa sem pressa e ausência de máscaras.
* **Identidade `@vitral_luz_suave`:**
  * Fundo papel creme (`#F6F2E9`), texto marrom café (`#3D3228`), superfícies `#FCFBF7` com borda `#E6DDD0`.
  * **Cor de Destaque da Estação 2 (Eixo 2 — Formar & Enraizar):** **Âmbar / Dourado Suave (`#D99B52` / `#E8C37D`)** em transição para **Azul Calmo (`#7E9EB2`)**, com ícone linear de planta crescendo.
  * Tipografia: `Montserrat` (títulos) e `Inter` (corpo e UI).
* **Regra de Ouro:** *"Trilha, não meta / fila indiana"*. As práticas espirituais **nunca** devem ser apresentadas como checklist de desempenho ou obrigação moral. Sem barra de progresso obrigatória, sem gamificação e com permissão explícita para **pausa e retorno sem culpa**.

## 2. Formato de Consumo

Padrão híbrido leve (**Leitura de Resumo na Web + Download Direto em `/downloads/estacao-2/`**):

* **Na tela (Web):** Cards limpos organizados em duas seções visuais (**Etapa 1: Passos 1–8** e **Etapa 2: Passos 9–17**), exibindo número, título oficial, foco em 1–2 linhas e botão de download direto (`PDF`).
* **Nos arquivos locais (Cloudflare Pages):** Servidos diretamente de `/downloads/estacao-2/` com atributo `download` e nomenclatura previsível (ignorando qualquer arquivo ou subpasta `old` ou `old v2`).

## 3. Arquitetura Visual da Página (`/estacoes/2-caminhada`)

1. **Breadcrumb & Voltar:** `← Voltar para a Mesa Posta (/)` e atalho para `Estação 1 (1 · Acolhida)`.
2. **Hero da Estação (Destaque Âmbar/Dourado → Azul Calmo):**
   * Ícone linear de planta crescendo.
   * Rótulo público em destaque: **`2 · Caminhada`**
   * Rótulo técnico discreto: `Estação 2 — Praticando o Caminho · 17 passos (2 etapas)`
   * Pergunta-chave: *"Como vivo?"*
   * Subtítulo acolhedor: *"Os primeiros passos no ritmo de Jesus. Você não caminha sozinho — sem pressa, sem culpa e no seu tempo."*
   * Nota de integração contínua: destacar que as ferramentas **C.A.F.É.** e **G.A.P.I.S.** (conhecidas na Estação 1) seguem vivas aqui, especialmente na Regra de Vida (Passo 7), no Descanso (Passo 9) e na Oração (Passo 10).
3. **Seção Etapa 1 — Fundamentos da Formação Espiritual (Passos 1 a 8):** Grid limpo de cartões (mobile: 1 coluna; desktop: 2 ou 3 colunas).
4. **Banner Discreto de Ponte:** Card suave entre as duas etapas com download do **Guia de Transição — Etapa 1 para Etapa 2**.
5. **Seção Etapa 2 — As 9 Práticas do Caminho (Passos 9 a 17):** Grid limpo de cartões (mobile: 1 coluna; desktop: 2 ou 3 colunas).
6. **Bloco de Apoio para Facilitadores & Liderança:** Cartão em tom creme diferenciado com:
   * Download da **Apostila do Facilitador — Estação 2**.
   * Download do **Guia de Transição — Estação 2 → Estação 3**.
7. **Conexão com `/recursos`:** Atalhos diretos para **C.A.F.É.**, **G.A.P.I.S.** e **Termômetro do Ritmo (Sinal Verde)**.
8. **Navegação entre Estações (Saída Natural):**
   * *Anterior:* `← 1 · Acolhida` (`/estacoes/1-acolhida`)
   * *Próxima:* `3 · Raízes →` (`/estacoes/3-raizes`)
9. **Rodapé Institucional:** Assinatura *"A mesa está posta. O vitral tem espaço para você. A luz continua passando."* + `comunidadevitral.com.br`.

## 4. Mapeamento Oficial de Conteúdo e Downloads

### Etapa 1 · Fundamentos da Formação Espiritual (Passos 1 a 8)

| Nº | Título Oficial do Passo | Foco / Resumo na Tela | Arquivo Sugerido (`/downloads/estacao-2/`) |
| :-: | :--- | :--- | :--- |
| **1** | O Convite para ser Aprendiz | *Talmid*, cristão vs. aprendiz e a tríade *"Esteja com Jesus, Torne-se como Ele, Faça como Ele fez"*. | `estacao-2-passo-01.pdf` |
| **2** | A Formação que Começa em Deus | As 6 forças que nos formam e parceria com a graça de Deus (Fp 2.13). | `estacao-2-passo-02.pdf` |
| **3** | O Caminho da Transformação | 3 estratégias insuficientes vs. prática, hábito e caráter. | `estacao-2-passo-03.pdf` |
| **4** | As Práticas que nos Formam | Visão geral das 9 práticas espirituais como treliça de vida. | `estacao-2-passo-04.pdf` |
| **5** | Dor e Sofrimento | Negar/anestesiar vs. oração do Getsêmani (notar e nomear a dor). | `estacao-2-passo-05.pdf` |
| **6** | Cura do Pecado | Pecado cometido, sofrido e herdado; culpa vs. vergonha; confissão e alívio. | `estacao-2-passo-06.pdf` |
| **7** | Minha Regra de Vida | Treliça pessoal com 2 a 3 práticas, lente do **C.A.F.É.** e cultura de recomeço. | `estacao-2-passo-07.pdf` |
| **8** | Vida em Comunidade | As 4 camadas relacionais (Íntimos, Amigos, Aldeia, Tribo) e comunidade intencional. | `estacao-2-passo-08.pdf` |

* **Ponte Interna:** `guia-transicao-etapa-1-para-2.pdf` — *Guia de Transição: da Etapa 1 para a Etapa 2*.

### Etapa 2 · As 9 Práticas do Caminho (Passos 9 a 17)

| Nº | Título Oficial do Passo | Foco / Resumo na Tela | Arquivo Sugerido (`/downloads/estacao-2/`) |
| :-: | :--- | :--- | :--- |
| **9** | O Descanso como Ritmo de Graça | Combate à pressa, *"o que cabe na sua xícara"*, **C.A.F.É.** e princípio do sábado. | `estacao-2-passo-09.pdf` |
| **10** | O Ritmo da Oração | Oração planejada, espontânea e de presença; uso prático do **G.A.P.I.S.** | `estacao-2-passo-10.pdf` |
| **11** | O Jejum como Espaço para Deus | *Tsom*, tipos de jejum (alimentos, mídias, confortos) e solidariedade. | `estacao-2-passo-11.pdf` |
| **12** | O Silêncio como Espaço Sagrado | Silêncio e solitude como espaço de escuta e confiança. | `estacao-2-passo-12.pdf` |
| **13** | A Generosidade como Estilo de Vida | Lógica do mundo vs. Reino e as 3 tensões de Mateus 6. | `estacao-2-passo-13.pdf` |
| **14** | A Meditação como Leitura Orante | *Hagah* e os 4 movimentos da *Lectio Divina* (NVT). | `estacao-2-passo-14.pdf` |
| **15** | A Comunidade como Corpo de Cristo | Unidade na diversidade, marcas saudáveis e os 3 ritmos de Jesus. | `estacao-2-passo-15.pdf` |
| **16** | O Serviço como Expressão do Reino | Bacia e toalha, humildade, dons e limites saudáveis. | `estacao-2-passo-16.pdf` |
| **17** | O Testemunho como Coerência de Vida | *Martys*, carta viva e ponte natural para a Estação 3 (*Fundamentos da Fé*). | `estacao-2-passo-17.pdf` |

### Materiais Complementares (Fora da contagem dos 17 passos)

* **Apostila do Facilitador — Estação 2:** `estacao-2-apostila-facilitador.pdf`
* **Guia de Transição (`2 → 3`):** `guia-transicao-2-para-3.pdf`

> **Regra de Higiene:** Ignorar completamente quaisquer subpastas ou arquivos contendo `old` ou `old v2`.

## 5. Critérios de Aceite Binários (Validação do Agente)

Antes de considerar `/estacoes/2-caminhada` concluída, o agente deve responder **SIM** para todos os itens abaixo:

1. **Rota correta:** A página responde em `/estacoes/2-caminhada`? `[SIM / NÃO]`
2. **Acesso aberto:** A página funciona 100% sem login, senha, cadastro ou controle de membros? `[SIM / NÃO]`
3. **Tema e Paleta:** O fundo creme papel (`#F6F2E9`), texto marrom café (`#3D3228`) e destaques do Eixo 2 (Âmbar/Dourado `#E8C37D` e Azul Calmo `#7E9EB2`) estão aplicados? `[SIM / NÃO]`
4. **Regra de Ouro:** Não há barra de progresso obrigatória, gamificação, placar de práticas ou trava sequencial entre passos? `[SIM / NÃO]`
5. **Nomenclatura dupla:** O rótulo público (`2 · Caminhada`) e o técnico (`Estação 2 — Praticando o Caminho`) estão ambos visíveis e claros? `[SIM / NÃO]`
6. **Integridade dos 17 passos em 2 etapas:** Os Passos 1–8 (Etapa 1) e 9–17 (Etapa 2) estão claramente separados, na ordem correta, com links para `/downloads/estacao-2/`? `[SIM / NÃO]`
7. **Nota C.A.F.É. e G.A.P.I.S.:** A integração contínua com **C.A.F.É.** e **G.A.P.I.S.** está explícita e com links para `/recursos`? `[SIM / NÃO]`
8. **Materiais de apoio:** A **Apostila do Facilitador**, o **Guia de Transição Etapa 1→2** e o **Guia de Transição `2 → 3`** possuem cards/links de download dedicados? `[SIM / NÃO]`
9. **Higiene de arquivos:** Nenhum arquivo ou pasta `old` / `old v2` foi referenciado ou exposto na interface? `[SIM / NÃO]`
10. **Navegação entre estações:** Existem links claros para voltar à **Estação 1** (`/estacoes/1-acolhida`) e avançar para a **Estação 3** (`/estacoes/3-raizes`)? `[SIM / NÃO]`
11. **Responsividade mobile-first:** Todos os cards, botões de download e textos têm boa leitura e espaçamento no celular? `[SIM / NÃO]`