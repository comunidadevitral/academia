import os
import re

files = [
    'index.html',
    'recursos/index.html',
    'sobre/index.html',
    'estacoes/1-acolhida/index.html',
    'estacoes/2-caminhada/index.html',
    'estacoes/3-raizes/index.html',
    'estacoes/4-servico/index.html',
    'estacoes/5-cuidado/index.html'
]

for f in files:
    if not os.path.exists(f):
        continue
    with open(f, 'r') as file:
        s = file.read()
    
    # 1. Remover hero-eyebrow-chip (a eyebrow acima do h1)
    s = re.sub(r'<div class="hero-eyebrow">.*?</div>', '', s, flags=re.S)
    
    # 2. Corrigir contraste do subtitle (remover estilo e garantir cor válida)
    s = re.sub(r'class="subtitle" style="color: var\(--bg-cream\);"', 'class="subtitle"', s)
    
    with open(f, 'w') as file:
        file.write(s)
    print(f"Corrigido: {f}")
