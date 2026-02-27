# Laboratório do Mapa Logístico

Aplicação interativa em Python para visualização do diagrama de bifurcação do mapa logístico.

## Equação

x(n+1) = r x(n)(1 - x(n))

## Funcionalidades

- Diagrama de bifurcação em alta resolução
- Controle interativo de:
  - r mínimo
  - r máximo
  - número de iterações
  - resolução
- Painel explicativo sobre regimes dinâmicos
- Zoom interativo no gráfico

## Regimes Dinâmicos

- 0 < r < 1 → Extinção
- 1 < r < 3 → Ponto fixo
- r = 3 → Primeira bifurcação
- r ≈ 3.5699 → Início do caos
- 3.57 < r < 4 → Regime caótico

## Instalação

```bash
pip install -r requirements.txt
```

## Execução

```bash
python main.py
```

## Autor

Francisco Neto Alves Soares