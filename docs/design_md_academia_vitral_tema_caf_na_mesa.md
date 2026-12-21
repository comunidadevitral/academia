---
name: Academia de Ensino Vitral
description: Portal da Academia de Ensino da Comunidade Vitral — Tema Marca Nova (Trilha Vitral v3.4)
colors:
  primary: "#5D4037"
  primary-deep: "#3E2723"
  secondary: "#6D4C41"
  secondary-tint: "#EFEBE9"
  secondary-lighter: "#D7CCC8"
  neutral-dark: "#2E1B16"
  neutral-muted: "#6D4C41"
  neutral-border: "#B0A49A"
  neutral-surface: "#FCFBF7"
  neutral-bg: "#F6F2E9"
  neutral-white: "#ffffff"
  gema-safira: "#2f5f92"
  gema-esmeralda: "#3f6f5a"
  gema-ambar: "#d99b2b"
  gema-rubi: "#b3493a"
  gema-station-1: "#3f6f5a"
  gema-station-2: "#5D4037"
  gema-station-3: "#2f5f92"
  gema-station-4: "#d99b2b"
  gema-station-5: "#b3493a"
  eixo-1: "#3f6f5a"
  eixo-2: "#2f5f92"
  eixo-3: "#b3493a"
typography:
  display:
    fontFamily: "Montserrat", system-ui, -apple-system, "Segoe UI", Roboto, sans-serif
    fontSize: "clamp(2.1rem, 5vw, 3.6rem)"
    fontWeight: 700
    lineHeight: 1.15
    letterSpacing: "-0.015em"
  heading:
    fontFamily: "Montserrat", system-ui, -apple-system, "Segoe UI", Roboto, sans-serif
    fontSize: "clamp(1.6rem, 3.4vw, 2.4rem)"
    fontWeight: 700
    lineHeight: 1.2
    letterSpacing: "-0.02em"
  body:
    fontFamily: "Montserrat", system-ui, -apple-system, "Segoe UI", Roboto, sans-serif
    fontSize: "clamp(1.02rem, 1.5vw, 1.15rem)"
    fontWeight: 400
    lineHeight: 1.6
  small:
    fontSize: 0.9rem
  label:
    fontSize: 0.74rem
    fontWeight: 700
    letterSpacing: 0.16em
    textTransform: uppercase
rounded:
  sm: 10px
  md: 16px
  pill: 999px
spacing:
  section: "clamp(3.25rem, 8vw, 6.5rem)"
  space: "clamp(1.25rem, 3.4vw, 2.5rem)"
  maxw: 1120px
components:
  button-primary:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.neutral-white}"
    rounded: "{rounded.sm}"
    padding: "13px 26px"
    minHeight: 48px
    fontWeight: 700
    fontSize: 0.98rem
    shadow: "{shadows.md}"
  button-primary-hover:
    backgroundColor: "{colors.primary-deep}"
    textColor: "{colors.neutral-white}"
    rounded: "{rounded.sm}"
    padding: "13px 26px"
    minHeight: 48px
    fontWeight: 700
    fontSize: 0.98rem
    shadow: "{shadows.lg}"
  button-secondary:
    backgroundColor: "transparent"
    borderColor: "{colors.primary}"
    textColor: "{colors.primary}"
    rounded: "{rounded.sm}"
    padding: "13px 26px"
    minHeight: 48px
    fontWeight: 700
    fontSize: 0.98rem
  button-ghost:
    backgroundColor: "transparent"
    textColor: "{colors.neutral-dark}"
    rounded: "{rounded.sm}"
    padding: "0.5rem"
    minHeight: 48px
    minWidth: 48px
  navigation:
    headerHeight: 64px
    headerBg: "rgba(255, 255, 255, 0.9)"
    borderColor: "{colors.neutral-border}"
    itemColor: "{colors.neutral-dark}"
    itemActiveColor: "{colors.primary}"
    itemFontSize: 0.95rem
    itemFontWeight: 500
  hero:
    bgGradient: "linear-gradient(180deg, {colors.secondary-tint} 55%, {colors.neutral-white} 100%)"
    accentStripe: "{colors.gema-safira}, {colors.gema-esmeralda}, {colors.gema-ambar}, {colors.gema-rubi}"
    eyebrowColor: "{colors.primary-deep}"
    titleColor: "{colors.neutral-dark}"
    textColor: "{colors.neutral-muted}"
  card:
    backgroundColor: "{colors.neutral-white}"
    borderColor: "{colors.neutral-border}"
    borderWidth: 1px
    rounded: "{rounded.md}"
    shadow: "{shadows.md}"
    shadowHover: "{shadows.lg}"
  section-alt:
    backgroundColor: "{colors.secondary-tint}"
    borderColor: "{colors.neutral-border}"

---

# Design System: Academia de Ensino Vitral

## Overview

**Creative North Star: "Tema Marca Nova — A Mesa Posta"**

A Academia de Ensino Vitral é o portal da jornada de discipulado da Comunidade Vitral (IPIB São José do Rio Preto), organizada em 5 estações e 3 eixos (Acolher & Pertencer, Formar & Enraizar, Enviar & Multiplicar). A identidade visual adota o **Tema Marca Nova**: cores terrosas e sóbrias derivadas do petróleo (#5D4037) e do sage (#6D4C41), com a assinatura cromática das 4 gemas do vitral (safira, esmeralda, ambar, rubi) usada exclusivamente como acento — nunca como cor de texto corrido.

A atmosfera é de acolhimento silencioso, como uma mesa posta em manhã de domingo: leve, sem máscaras, com respiro visual. O texto principal (#2E1B16 sobre #FFFFFF) cumpre contraste WCAG AA (≥ 4.5:1). As cores de acento (petróleo, sage, gemas) nunca aparecem como texto corrido sobre fundo claro sem contraste adequado.

**Key Characteristics:**
- Paleta baseada em petróleo, sage, off-black e gemas do vitral
- Tira de 4 gemas (`--grad-gemas`) como assinatura cromática da marca
- Montserrat como única família tipográfica (display, heading, body)
- Áreas de toque mínima de 48×48dp em todos os elementos interativos mobile
- Anel de foco visível `2px solid --petroleo` com offset 2px para navegação por teclado
- Sem gradientes animados, sem paletas paralelas, sem cores fora do sistema documentado

## Colors

Paleta terrosa e sóbria do Tema Marca Nova. As gemas são acento e assinatura da marca; nunca texto corrido.

### Primary / Neutral
- **Petróleo** (#5D4037): Cor primária da marca. Usada em botões primários, texto de rótulos técnicos, bordas ativas e sombras tingidas.
- **Petróleo Deep** (#3E2723): Estado hover dos botões primários e contraste máximo.
- **Off-black** (#2E1B16): Texto principal e títulos. Cumpre 4.5:1 sobre fundo branco e creme claro.
- **Neutral Muted** (#6D4C41): Texto secundário, legendas e rótulos discretos.
- **Neutral Border** (#B0A49A): Divisores, contornos de cards e tabelas.
- **Neutral Surface** (#FCFBF7): Fundo de cards e áreas de destaque leve.
- **Neutral BG** (#F6F2E9): Fundo principal (textura sutil de papel creme).
- **Neutral White** (#ffffff): Fundo do corpo e superfície móvel.

### Gema / Acento (Tira de 4)
- **Safira** (#2f5f92): Estação 3 · Raízes. Eixo 2.
- **Esmeralda** (#3f6f5a): Estação 1 · Acolhida. Eixo 1.
- **Ambar** (#d99b2b): Estação 4 · Serviço. Eixo 3.
- **Rubi** (#b3493a): Estação 5 · Cuidado.

### Estações / Eixos
- **Station 1 — Acolher & Pertencer**: Esmeralda (#3f6f5a)
- **Station 2 — Formar & Enraizar**: Petróleo (#5D4037)
- **Station 3 — Fundamentar**: Safira (#2f5f92)
- **Station 4 — Servir**: Ambar (#d99b2b)
- **Station 5 — Enviar**: Rubi (#b3493a)

**The Gems Rule.** As gemas são acento e assinatura cromática. Nunca usá-las como cor de texto corrido (não cumprem WCAG AA para texto). Usar apenas em tiras, círculos de ícone, bordas de painel e destaques pontuais.

**The Contrast Rule.** Texto principal `#2E1B16` sobre `#FFFFFF` ou `#F6F2E9` cumpre 4.5:1 (WCAG AA). Texto branco sobre `--ambar` (#d99b2b, 2.4:1) é proibido — usar `--off-black`.

## Typography

**Display / Heading / Body Fonts:** Montserrat com fallbacks system-ui, -apple-system, "Segoe UI", Roboto. Família única para toda a interface; sem Inter nem outras famílias secundárias.

### Hierarchy
- **Display** (700, clamp(2.1rem, 5vw, 3.6rem), 1.15, -0.015em): Títulos hero e seções principais.
- **Heading** (700, clamp(1.6rem, 3.4vw, 2.4rem), 1.2, -0.02em): Títulos de estações e blocos.
- **Body** (400, clamp(1.02rem, 1.5vw, 1.15rem), 1.6): Texto corrido, parágrafos e descrições.
- **Small** (0.9rem): Texto mínimo — nada abaixo disso.
- **Label** (700, 0.74rem, 0.16em letter-spacing, uppercase): Eyebrows, rótulos técnicos e metadados.

## Layout

Grid, container e comportamento com valores observados no código.

- **Container:** `max-width: 1120px`, `margin: 0 auto`, `padding: 0 1rem`.
- **Section padding:** `clamp(3.25rem, 8vw, 6.5rem)`; desktop (768px+) `6rem 0`.
- **Space:** `clamp(1.25rem, 3.4vw, 2.5rem)`.
- **Header fixo:** altura 64px, `position: fixed`, `top: 0`, `backdrop-filter: blur(10px)`, borda inferior `1px solid #B0A49A`, `z-index: 100`.
- **Bottom-nav mobile:** fixo na parte inferior, `justify-content: space-around`, `padding: 0.5rem 0`, `z-index: 90`, área de toque mínima 48×48dp.
- **Hero:** `padding-top: 96px`, `padding-bottom: 4rem` (mobile) / `5rem` (desktop), gradiente `--sage-claro` 55% → branco 100%, faixa `--grad-gemas` de 6px na base.
- **Breakpoint único:** 768px (desktop mostra nav desktop e oculta bottom-nav; mobile inverte).

## Elevation & Depth

Sombras tingidas de petróleo, nunca preto.

### Shadow Vocabulary
- **shadow-sm:** `0 1px 2px rgba(0, 95, 107, 0.10)` — elevação sutil (bottom-nav mobile).
- **shadow-md:** `0 4px 12px rgba(0, 95, 107, 0.12)` — cards em repouso e botões primários.
- **shadow-lg:** `0 12px 32px rgba(0, 95, 107, 0.18)` — cards em hover e estados elevados.
- **shadow-card:** `0 6px 18px rgba(61, 50, 40, 0.06)` — variação de card no Tema Café na Mesa (mantida para retrocompatibilidade).

**The Elevation Rule.** Sombras são tingidas com tons da paleta (petróleo/sage), nunca `rgba(0,0,0,...)`. Use `--shadow-md` para componentes em repouso e `--shadow-lg` para estados ativos/hover.

## Shapes

- **Radius sm (10px):** Botões, pills, inputs, elementos interativos.
- **Radius md (16px):** Cards e painéis.
- **Radius pill (999px):** Badges, rótulos técnicos, elementos alongados horizontalmente.
- **Ícone circular da estação:** 68px (mobile) / 76px (desktop), `border-radius: 50%`, fundo tingido com a gema da estação a 14% de opacidade.

## Components

### Primary Button
Fundo `#5D4037`, texto branco, raio 10px, padding 13px 26px, altura mínima 48px, sombra `--shadow-md`. Hover: `#3E2723` + `--shadow-lg`.

### Secondary Button
Fundo transparente, borda `1px solid #5D4037`, texto `#5D4037`. Hover: fundo `rgba(93, 64, 55, 0.08)`.

### Ghost Button
Fundo transparente, texto `#2E1B16`. Hover: texto `#6D4C41` (sage).

### Navigation (Header Desktop + Bottom-nav Mobile)
Quatro itens idênticos em ambos os níveis: Início, Jornada, Recursos, Sobre. Item ativo com `aria-current="page"` e `class="active"`. Links desktop com sublinhado animado (`--teal-primary` = petróleo). Botão de alternância de tema (claro/escuro) em ambos os níveis.

### Hero
Título centralizado, subtitle, 1 CTA primário (mobile: coluna; desktop: linha). Faixa `--grad-gemas` de 6px na base do hero.

### Card-recurso
Fundo branco, borda `1px solid #B0A49A`, raio 10px, sombra `--shadow-md`, padding 1.75rem. Hover: eleva 1px e sombra `--shadow-lg`. Ícone 2rem, título `var(--size-h3)`, pergunta em `--teal-primary`, CTA alinhado à esquerda na base do card.

### Station Card (Jornada)
Ícone circular com cor da gema da estação, título (h4), pergunta em petróleo, fruto em muted, descrição em corpo, duração em pílula, CTA primário (disabled para estações não liberadas). Eixos com rótulo em pílula colorida (Eixo 1/2/3). Desktop: grid 3 colunas (ícone + conteúdo + CTA); mobile: 1 coluna centralizada.

## Do's and Don'ts

### Do:
- Usar os tokens de `css/tokens.css`: Petróleo `#5D4037`, Sage `#6D4C41`, Off-black `#2E1B16`, Sage Claro `#EFEBE9`, Border `#B0A49A`, gemas do vitral.
- Aplicar Montserrat em todos os textos, via `var(--font-sans)`.
- Usar a tira de 4 gemas (25% cada) como assinatura da marca (`--grad-gemas`).
- Usar as gemas apenas como acento (tira, círculo do ícone, borda de painel), nunca como cor de texto corrido.
- Manter áreas de toque mínimo de 48×48dp em todos os elementos interativos mobile.
- Manter anel de foco visível `2px solid --petroleo` com offset `2px` para navegação por teclado.
- Respeitar a preferência `prefers-reduced-motion` desativando animações não essenciais.
- Manter a ordem tabular: header → conteúdo principal → bottom navigation (no mobile).

### Don't:
- Usar cores fora da paleta oficial sem justificativa documentada no DESIGN.md.
- Usar `--station-1` a `--station-5` ou as gemas como cor de texto (não cumprem WCAG AA para texto).
- Colocar texto branco sobre `--ambar` (`#d99b2b`, 2.4:1) — use `--off-black`.
- Deixar texto abaixo de `--small` (0.9rem).
- Criar funcionalidades secundárias que desviem do foco no discipulado.
- Ignorar o contraste mínimo 4.5:1 para texto principal sobre fundos claros.
- Reintroduzir gradientes animados (`gradient-shift`) ou paletas paralelas (`--station-1..5` do infográfico v3.3).
- Ignorar a Regra de Ouro: nunca barra de progresso obrigatória, gamificação, pontuação ou trava sequencial entre passos/estações.

---

*Última atualização: refresh a partir do código atual (Tema Marca Nova), alinhado ao site de referência `https://9b355236.academia-cc8.pages.dev/`.*
