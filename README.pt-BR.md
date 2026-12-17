<p align="center"><img src="assets/demo.gif" alt="ARA 1002 demo" width="720"></p>

<p align="center"><img src="assets/logo.svg" alt="ARA 1002 logo" width="120"></p>

# ARA 1002 — Atlas de Rios

**Nascente, foz, pontes e estações mapeadas ao longo da bacia — só na sua máquina.**

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![CI](https://github.com/allyxzs/ara1002/actions/workflows/ci.yml/badge.svg)

## O que faz

O ARA 1002 mapeia dados e lugares de um rio: ordena os lugares da foz à nascente, calcula extensão da bacia, desnível, gradiente e distância em linha reta, conta lugares por tipo e encontra o lugar mais próximo de uma coordenada.

- Mapa esquemático SVG da bacia com trechos clicáveis e fichas de lugares
- Gráfico de perfil de elevação gerado pelo próprio código
- Interface trilíngue EN (padrão) / PT / ES com preferência salva
- CLI + API JSON local, demo determinística offline

## Interface

![ARA 1002](assets/print.png)

## Gráfico gerado pelo próprio código

![chart](assets/grafico.svg)

## Como rodar localmente

Sem dependências externas. Só biblioteca padrão. (Python 3, só biblioteca padrão)

```bash
./bin/ara1002 demo
./bin/ara1002 atlas exemplo/lugares.json
./bin/ara1002 grafico assets/grafico.svg
./bin/ara1002 serve   # http://127.0.0.1:10020
make check
```

## Demo determinística

```text
ARA 1002 — River Atlas (demo, 2026-12-17)
- Foz Serena           mouth       km      0       4 m  Verde
- Nascente do Verde    source      km    128     980 m  Verde
6 places · length 128 km · drop 976 m · gradient 7.62 m/km
```

## Entrada de exemplo

See [`exemplo/`](exemplo/) — fictional, fixed data (reference date 2026-12-17), fully offline.

## API local

| Method | Route | Description |
|---|---|---|
| GET | `/api/health` | `{"ok":true,"agente":"ara1002","porta":10020}` |
| GET | `/api/demo` | deterministic demo atlas |
| POST | `/api/atlas` | analyze `{"places":[...]}` |

## Testes

```bash
make test
make check   # tests + chart byte-for-byte diff + demo + example
```

## Privacidade

Roda só em `127.0.0.1`, offline, sem telemetria, sem CDN e sem nuvem. Seus dados nunca saem da sua máquina. A interface é trilíngue (EN padrão, PT, ES) com a preferência salva em `localStorage`.

## Limites honestos

É um atlas local dos lugares que você fornece, com coordenadas ilustrativas na demo. **Não** substitui cartografia oficial, cartas de navegação nem órgãos ambientais.

## Licença

MIT © 2026 allyxzs. See [LICENSE](LICENSE).
