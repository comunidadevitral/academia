# Academia Vitral

> **Comunidade Vitral — IPIB São José do Rio Preto**  
> Hub centralizador estático da jornada de discipulado (**Trilha Vitral v3.4**), hospedado no **Cloudflare Pages**, com acesso 100% aberto (sem login ou controle de membros) e tema visual **Marca Nova** (alinhado ao site de referência `https://9b355236.academia-cc8.pages.dev/`).

---

## 1. Sobre o Projeto

A **Academia Vitral** substitui pastas soltas do Google Drive por uma porta de entrada acolhedora, limpa e aberta, onde qualquer pessoa — visitante, membro ou facilitador — encontra o seu próximo passo e baixa os materiais diretamente.

A arquitetura curricular oficial é a **Trilha Vitral (v3.4)**, organizada em **5 estações** (`1 · Acolhida` a `5 · Cuidado`) sob a **Regra de Ouro**: *"Trilha, não meta / fila indiana"*, com pausa e retorno sem culpa.

* **Estações da Jornada:** `1 · Acolhida`, `2 · Caminhada`, `3 · Raízes`, `4 · Serviço` e `5 · Cuidado`.
* **Estante de Apoio (`/recursos`):** ferramentas práticas (**C.A.F.É.**, **G.A.P.I.S.**, **Sinal Verde**), Guias de Transição (`1→2` a `4→5`), Apostilas do Facilitador e documentos-mestre.
* **Downloads diretos:** arquivos PDF/MD exportados do Google Drive (fonte de verdade editorial) e servidos diretamente de `/downloads/` via CDN da Cloudflare.

---

## 2. Tema Visual

O projeto adota o **Tema Marca Nova**, extraído do site de referência (`https://9b355236.academia-cc8.pages.dev/`). As cores, tipografia, componentes e regras de acessibilidade estão definidas em:

* **`css/tokens.css`** — fonte única de verdade visual (tokens CSS)
* **`docs/design_md_academia_vitral_tema_caf_na_mesa.md`** — DESIGN.md refrescado a partir do código atual (Tema Marca Nova)

### Paleta principal (Marca Nova)
| Token | Hex | Uso |
|-------|-----|-----|
| `--petroleo` | `#5D4037` | Cor primária, botões, rótulos técnicos |
| `--petroleo-deep` | `#3E2723` | Hover botões, contraste máximo |
| `--off-black` | `#2E1B16` | Texto principal, títulos |
| `--muted-nova` | `#6D4C41` | Texto secundário, legendas |
| `--border-nova` | `#B0A49A` | Divisores, bordas de cards |
| `--sage-claro` | `#EFEBE9` | Fundo hero, bandas alternadas |
| `--sage-lighter` | `#D7CCC8` | Fundo alternado suave |
| `--white` | `#ffffff` | Fundo do corpo, superfície móvel |
| `--safira` | `#2f5f92` | Gema — Estação 3 · Raízes / Eixo 2 |
| `--esmeralda` | `#3f6f5a` | Gema — Estação 1 · Acolhida / Eixo 1 |
| `--ambar` | `#d99b2b` | Gema — Estação 4 · Serviço / Eixo 3 |
| `--rubi` | `#b3493a` | Gema — Estação 5 · Cuidado |

**Regra de contraste (WCAG 2.1 AA):** Texto principal `#2E1B16` sobre `#FFFFFF` ou `#F6F2E9` cumpre ≥ 4.5:1. As gemas são acento e assinatura cromática — nunca texto corrido sobre fundo claro.

---

## 3. Mapa de Documentos Ativos (Fonte Única de Verdade)

| Arquivo | Papel (SSOT) |
| :--- | :--- |
| **`AGENTS.md`** | Contrato operacional para agentes (guardrails, ordem de leitura e resolução de conflitos). |
| **`README.md`** | Este documento — visão geral do repositório e estrutura de arquivos. |
| **`GLOSSARY.md`** | Vocabulário oficial (5 estações com rótulo público + técnico, ferramentas, 4 Atos, NVT). |
| **`CONTEXT.md`** | Propósito pastoral, público-alvo e fronteiras do produto (sem login, sem legado). |
| **`DESIGN.md`** | Tokens visuais (Tema Marca Nova), tipografia, acessibilidade e UX. |
| **`PROJECT_GUIDELINES.md`** | Engenharia, Git/commits, DoD e estrutura obrigatória de HTML/navegação (4 itens). |
| **`PRODUCT.md`** | Especificação geral do hub e arquitetura de rotas. |
| **`PRODUCT-estacao-1.md` .. `5.md`** | Especificações individuais das rotas `/estacoes/...` e critérios de aceite. |
| **`PRODUCT-recursos.md`** | Especificação da página `/recursos` e mapeamento de downloads. |

> **Arquivos legados:** `DIRETRIZES DE DESIGN VITRAL.md`, `REDME..md` e subpastas `old` não devem ser usados como fonte de verdade.

---

## 4. Estrutura de Pastas

```text
academia-vitral/
├── index.html                  # Home (A Mesa Posta / Mapa da Jornada)
├── recursos/index.html         # Estante de apoio (/recursos)
├── recursos/cafe.html          # C.A.F.É.
├── recursos/gapis.html         # G.A.P.I.S.
├── recursos/rci.html           # Rede de Relacionamentos Informais
├── sobre/index.html            # Sobre a Academia Vitral
├── estacoes/
│   ├── 1-acolhida/index.html   # Estação 1 — Trilha de Novos (9 passos)
│   ├── 2-caminhada/index.html  # Estação 2 — Praticando o Caminho (17 passos)
│   ├── 3-raizes/index.html     # Estação 3 — Fundamentos da Fé (8 passos)
│   ├── 4-servico/index.html    # Estação 4 — Serviço & Gestão (4 frentes)
│   └── 5-cuidado/index.html    # Estação 5 — Multiplicação & Envio (5 passos)
├── css/
│   └── tokens.css              # Tokens visuais (fonte única: DESIGN.md)
├── downloads/                  # PDFs/MDs servidos pelo Cloudflare Pages
│   ├── mapa-da-jornada.pdf
│   ├── trilha-vitral-v3.4.pdf
│   ├── transicoes/
│   └── estacao-1/ ... estacao-5/
└── docs/
    ├── design_md_academia_vitral_tema_caf_na_mesa.md   # DESIGN.md (Tema Marca Nova)
    ├── glossary_md_academia_vitral_v3_4.md             # GLOSSARY.md
    ├── context_md_academia_vitral_v3_4.md              # CONTEXT.md
    ├── product_md_academia_vitral.md                   # PRODUCT.md
    ├── product_md_esta_o_1_1_acolhida.md               # PRODUCT-estacao-1.md
    ├── product_md_esta_o_2_2_caminhada.md              # PRODUCT-estacao-2.md
    ├── product_md_esta_o_3_3_ra_zes.md                 # PRODUCT-estacao-3.md
    ├── product_md_esta_o_4_4_servi_o.md                # PRODUCT-estacao-4.md
    ├── product_md_esta_o_5_5_cuidado.md                # PRODUCT-estacao-5.md
    ├── product_md_recursos_recursos.md                 # PRODUCT-recursos.md
    ├── project_guidelines_md_academia_vitral.md        # PROJECT_GUIDELINES.md
    └── agents_md_academia_vitral.md                    # AGENTS.md
```

> **Nota:** As pastas em `/downloads/` estão vazias. Os arquivos PDF/MD não foram carregados (decisão do usuário: não inventar conteúdo editorial).

---

## 5. Navegação Obrigatória (4 Itens)

Tanto o `<nav class="nav-desktop">` quanto o `<nav class="bottom-nav">` (mobile) exibem os mesmos **4 itens**:

1. **Início** (`/`)
2. **Jornada** (`/#jornada`)
3. **Recursos** (`/recursos`)
4. **Sobre** (`/sobre`)

---

## 6. Deploy (Cloudflare Pages)

O projeto é **100% estático** (HTML5 + CSS + JS leve, sem backend). Basta conectar o repositório ao Cloudflare Pages sem comando de build complexo (apontar o diretório de saída para a raiz `/`).

---

## 7. Regras de Conflito

Se houver divergência entre documentos, prevalece:

1. `GLOSSARY.md` (termos)
2. `DESIGN.md` (visual)
3. `PRODUCT*.md` (escopo)
4. `PROJECT_GUIDELINES.md` (execução)

---

*"ver `docs/project_guidelines_md_academia_vitral.md` (fonte única da frase)"* · `comunidadevitral.com.br`
