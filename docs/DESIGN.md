---
name: Academia de Ensino Vitral
description: Portal da Academia de Ensino da Comunidade Vitral — jornada de discipulado em 5 estações e 3 eixos
colors:
  primary: "#005F6B"
  primary-deep: "#00434D"
  neutral-bg: "#E9EDE9"
  secondary: "#94A69A"
  dark: "#1F2421"
  muted: "#5B6B63"
  border: "#D7DED9"
  light: "#FFFFFF"
  gema-safira: "#2F5F92"
  gema-esmeralda: "#3F6F5A"
  gema-ambar: "#D99B2B"
  gema-rubi: "#B3493A"
typography:
  display:
    fontFamily: "Montserrat", sans-serif
    fontSize: "clamp(2.1rem, 5vw, 3.6rem)"
    fontWeight: 700
    lineHeight: 1.15
    letterSpacing: "-0.015em"
  heading:
    fontFamily: "Montserrat", sans-serif
    fontSize: "clamp(1.6rem, 3.4vw, 2.4rem)"
    fontWeight: 700
    lineHeight: 1.2
    letterSpacing: "-0.02em"
  body:
    fontFamily: "Montserrat", sans-serif
    fontSize: "clamp(1.02rem, 1.5vw, 1.15rem)"
    fontWeight: 400
    lineHeight: 1.6
    letterSpacing: "0em"
rounded:
  md: "10px"
  pill: "999px"
spacing:
  section: "clamp(3.25rem, 8vw, 6.5rem)"
  space: "clamp(1.25rem, 3.4vw, 2.5rem)"
  maxw: "1120px"
components:
  button-primary:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.light}"
    rounded: "{rounded.md}"
    padding: "13px 26px"
  button-primary-hover:
    backgroundColor: "{colors.primary-deep}"
    textColor: "{colors.light}"
    rounded: "{rounded.md}"
    padding: "13px 26px"
---
# Design System: Academia de Ensino Vitral

## Overview

**Creative North Star:** "The Editorial Sanctuary" — A welcoming digital space where seekers find clarity and belonging through a well-organized journey of discipleship, free from technical barriers and performance tracking. The interface embodies the warmth of community and the clarity of Scripture, inviting every visitor to explore their next step in faith.

A partir da v1.3, a Academia não tem design system próprio: ela **espelha a "Marca Nova" de `comunidadevitral.com.br`**. Os valores vivem em `css/tokens.css`, cópia fiel do `tokens.css` do site — mesma paleta, mesma Montserrat, mesmo raio, mesmas sombras tingidas de petróleo. A única adição da Academia é o vocabulário das **gemas do vitral** como acento das 5 estações e 3 eixos.

Internamente, os tokens legados (`--teal-primary`, `--size-h2`, `--shadow-soft`…) continuam existindo como *aliases* — apontam para os valores da Marca Nova e não definem nada novo. Isso mantém o CSS de componente intacto sem criar uma segunda fonte de verdade.

**Key Characteristics:**
- Acolhimento centrado no humano: cada elemento reduz atritos e cria ambiente acolhedor
- Aparência leve e translúcida: transparências suaves, camadas de luz, bordas sutis
- Simplicidade e propósito: nenhum ruído visual; cada componente tem função clara
- Comunidade e pertencimento: facilita transição entre online e convivência presencial
- Assinatura cromática: a tira de 4 gemas (safira · esmeralda · âmbar · rubi) identifica a marca

## Colors

One-sentence palette character: Petróleo profundo como identidade, sálvia clara como respiro, e as quatro gemas do vitral como acento — contraste acessível (WCAG 2.1 AA) e equilíbrio visual.

### Primary / Secondary / Neutral

- **Petróleo** (`--petroleo` · `#005F6B`): Identidade principal, headers, botões primários e destaques
- **Petróleo Deep** (`--petroleo-deep` · `#00434D`): Gradiente do banner, hover do botão primário
- **Sage** (`--sage` · `#94A69A`): Elementos de apoio, estados desabilitados e divisores sutis
- **Sage Lighter** (`--sage-lighter` · `#C6D6CC`): Contorno de estado concluído, texto sobre banner
- **Sage Claro** (`--sage-claro` · `#E9EDE9`): Fundo de bandas alternadas, hero, badges e hovers leves
- **Off-black** (`--off-black` · `#1F2421`): Textos principais, títulos e superfícies escuras
- **Muted** (`--muted-nova` · `#5B6B63`): Texto secundário, legendas, breadcrumb e rodapé
- **Border** (`--border-nova` · `#D7DED9`): Divisores, contornos de tabela e limites de banda
- **Pure White** (`--white` · `#FFFFFF`): Fundos de cards e texto sobre fundos escuros

### Gemas do Vitral

As quatro gemas são a assinatura cromática da Comunidade Vitral. Aparecem como **tira de 6px, 25% cada**, no hero, nas seções escuras e no card de encerramento.

- **Safira** (`--safira` · `#2F5F92`): 1º quarto da tira; acento da Estação 3 e do Eixo 2
- **Esmeralda** (`--esmeralda` · `#3F6F5A`): 2º quarto da tira; acento da Estação 1 e do Eixo 1
- **Âmbar** (`--ambar` · `#D99B2B`): 3º quarto da tira; acento da Estação 4 e de alertas
- **Rubi** (`--rubi` · `#B3493A`): 4º quarto da tira; acento da Estação 5 e do Eixo 3

### Named Rules

**The Contrast Rule.** Texto principal `#1F2421` sobre `#FFFFFF` ou `#E9EDE9` cumpre 4.5:1 (WCAG AA). Texto `#FFFFFF` sobre `#005F6B` cumpre 7:1.

**The Gems Rule.** As gemas são **acento, nunca texto corrido**. Texto branco sobre `--ambar` (`#D99B2B`) reprova WCAG AA (2.4:1) — onde houver âmbar cheio, o texto é `--off-black`.

**The Touch Area Rule.** Todos os elementos interativos no mobile possuem área mínima de toque de 48×48dp.

## Typography

**Display / Body / Label Fonts:** Montserrat (400, 500, 600, 700) com fallback `system-ui`, a mesma família do site. Não há segunda família — `--font-serif` aponta para `--font-sans`.

### Hierarchy

A escala é fluida (`clamp()`, sem breakpoints fixos) e vive em `css/tokens.css`:

- **Display / H1** (`--h1` · `clamp(2.1rem, 5vw, 3.6rem)`, weight 700, line-height 1.15, letter-spacing -0.015em): Título do hero e H1 da página
- **Heading / H2** (`--h2` · `clamp(1.6rem, 3.4vw, 2.4rem)`, weight 700, line-height 1.2, letter-spacing -0.02em): Títulos de seção
- **Subheading / H3** (`--h3` · `clamp(1.2rem, 2.2vw, 1.5rem)`, weight 700, line-height 1.25): Subseções e títulos de card (H3/H4)
- **Body** (`--body` · `clamp(1.02rem, 1.5vw, 1.15rem)`, weight 400, line-height 1.6): Texto corrido, descrições e formulários
- **Small** (`--small` · `0.9rem`, weight 400/600): Legendas, metadados e notas de rodapé
- **Label** (`--label` · `0.74rem`, weight 700, letter-spacing 0.16em, maiúsculas): Rótulos de seção (*eyebrow*) e metadados

**Aliases legados:** `--size-h2`, `--size-h3`, `--size-h4`, `--size-body`, `--size-small` e `--size-display` continuam válidos e apontam para os tokens acima (`--size-h4` → `--h3`, igualando o título de card ao site).

**Usage rule:** todo texto usa Montserrat via `var(--font-sans)`; títulos de seção usam `--h2`, títulos de card usam `--h3`, corpo usa `--body`. Nenhum texto abaixo de `--small` (0.9rem).

## Layout

- Container: `max-width: var(--maxw)` (1120px), `margin: 0 auto`, padding lateral `1rem`.
- Seções: `padding: var(--section) 0` (`clamp(3.25rem, 8vw, 6.5rem)`).
- Espaçamento interno: `var(--space)` (`clamp(1.25rem, 3.4vw, 2.5rem)`).
- Grid de jornada: cards de estação em coluna única no mobile; no desktop (`min-width: 768px`), ícone · conteúdo · ação em linha.
- Banda alternada: `.section-alt` aplica `--sage-claro` com bordas `--border-nova` em cima e embaixo.
- Breakpoint único de suporte: `768px` (nav desktop × bottom nav).

## Elevation & Depth

**Shadow Vocabulary** (tingidas de petróleo, não de preto):

- **Shadow SM** (`--shadow-sm` · `0 1px 2px rgba(0,95,107,.10)`): bordas elevadas, chips
- **Shadow MD** (`--shadow-md` · `0 4px 12px rgba(0,95,107,.12)`): hover de botão e card
- **Shadow LG** (`--shadow-lg` · `0 12px 32px rgba(0,95,107,.18)`): card do 404, elementos flutuantes
- **Card em repouso** (`0 6px 18px rgba(0,67,77,.07)`) e **card em hover** (`0 12px 28px rgba(0,67,77,.12)`) — sombra própria de card, mais larga e mais suave que `--shadow-md`.

**Explicit approach:** camadas de luz e sombra sutis expressam clareza e conexão espiritual, inspiradas na estética do vitral. Não há sombras estruturais pesadas; apenas camadas ambientais que sugerem profundidade sem competir com o conteúdo.

## Shapes

**Corner radius strategy:**
- `--radius: 10px`: cards, botões, painéis e tabelas
- `--radius-pill: 999px`: badges, chips, pílulas de duração e eyebrows

**Borders:** os cards **não têm borda** — a separação vem da sombra sobre `--white`. Bordas de 1px `--border-nova` ficam para divisores, tabelas, bandas e header.

**Form language:** cantos levemente arredondados transmitindo acolhimento; nenhuma forma geométrica extrema ou agressiva.

## Components

### Primary Button

Character line: Botão que convida à ação principal com a cor de identidade profunda.

- **Shape:** Cantos 10px, `border: 1px solid transparent`
- **Color:** Fundo `--petroleo`, texto `#FFFFFF`
- **Hover:** Fundo `--petroleo-deep` + sombra `0 12px 26px rgba(0,95,107,.30)`
- **Active:** Escala `scale(0.98)`
- **Disabled:** Fundo `--sage-claro`, texto `--off-black`, borda tracejada `--sage`, cursor `not-allowed`

### Secondary Button

Character line: Ação secundária que se revela através de borda, não de preenchimento.

- **Shape:** Cantos 10px, `border: 1px solid --petroleo`
- **Color:** Fundo transparente, texto `--petroleo`
- **Hover:** Background `rgba(0,95,107,.08)`

### Ghost Button

Character line: Link e ações neutras que se integram ao conteúdo.

- **Color:** Texto `--off-black`, fundo transparente
- **Hover:** Cor da fonte muda para `--sage`

### Card (Trilha / Recurso / RCI)

- **Fundo:** `#FFFFFF`
- **Borda:** nenhuma
- **Sombra:** `0 6px 18px rgba(0,67,77,.07)`
- **Hover:** `transform: translateY(-1px); box-shadow: 0 12px 28px rgba(0,67,77,.12)`
- **Border radius:** 10px (`--radius`)
- **Acento da estação:** a gema tinge o círculo do ícone (opacidade 0.14) e o contorno de estado atual — nunca vira cor de texto

### Navigation

- **Bottom Nav (mobile):** Fundo `#FFFFFF`, borda superior `1px solid --border-nova`, sombra `0 -2px 8px rgba(0,67,77,.06)`, texto `--muted-nova`, ativo em `--petroleo` com `aria-current="page"`. **3 itens:** Início, Jornada, Recursos.
- **Top Bar (desktop):** Fundo `rgba(255,255,255,.9)`, `backdrop-filter: blur(10px)`, borda inferior `1px solid --border-nova`

### Hero

- **Fundo:** `linear-gradient(180deg, var(--sage-claro) 55%, #ffffff 100%)`
- **Assinatura:** tira inferior de 6px com `--grad-gemas` (safira 0–25%, esmeralda 25–50%, âmbar 50–75%, rubi 75–100%)
- **Eyebrow:** pílula `rgba(0,95,107,.08)` com borda `rgba(0,95,107,.25)`, texto `--petroleo`, `--label`
- **Sem animação de gradiente** — a tira é estática

## Do's and Don'ts

### Do

- Usar os tokens de `css/tokens.css`: Petróleo `#005F6B`, Sage `#94A69A`, Off-black `#1F2421`, Sage Claro `#E9EDE9`, Border `#D7DED9`
- Aplicar Montserrat em todos os textos, via `var(--font-sans)`
- Usar a tira de 4 gemas (25% cada) como assinatura da marca
- Usar as gemas apenas como acento (tira, círculo do ícone, borda de painel), nunca como cor de texto corrido
- Manter áreas de toque mínimo de 48×48dp em todos os elementos interativos mobile
- Manter anel de foco visível `2px solid --petroleo` com offset `2px` para navegação por teclado
- Respeitar a preferência `prefers-reduced-motion` desativando animações não essenciais

### Don't

- Usar cores fora da paleta oficial sem justificativa documentada
- Usar `--station-1` a `--station-5` ou as gemas como cor de texto (não cumprem WCAG AA para texto)
- Colocar texto branco sobre `--ambar` (`#D99B2B`, 2.4:1) — use `--off-black`
- Deixar texto abaixo de `--small` (0.9rem)
- Criar funcionalidades secundárias que desviem do foco no discipulado
- Ignorar o contraste mínimo 4.5:1 para texto principal sobre fundos claros
- Reintroduzir gradientes animados (`gradient-shift`) ou paletas paralelas (`--station-1..5` do infográfico v3.3)
- Descuidar da ordem tabular: header → conteúdo principal → bottom navigation (no mobile)
