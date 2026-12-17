<p align="center"><img src="assets/demo.gif" alt="ARA 1002 demo" width="720"></p>

<p align="center"><img src="assets/logo.svg" alt="ARA 1002 logo" width="120"></p>

# ARA 1002 — Atlas de Ríos

**Nacimiento, desembocadura, puentes y estaciones mapeados a lo largo de la cuenca — solo en tu máquina.**

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![CI](https://github.com/allyxzs/ara1002/actions/workflows/ci.yml/badge.svg)

## Qué hace

ARA 1002 mapea datos y lugares de un río: ordena los lugares de la desembocadura al nacimiento, calcula longitud de la cuenca, desnivel, gradiente y distancia en línea recta, cuenta lugares por tipo y encuentra el lugar más cercano a una coordenada.

- Mapa esquemático SVG de la cuenca con tramos clicables y fichas de lugares
- Gráfico de perfil de elevación generado por el propio código
- Interfaz trilingüe EN (por defecto) / PT / ES con preferencia guardada
- CLI + API JSON local, demo determinista sin conexión

## Interfaz

![ARA 1002](assets/print.png)

## Gráfico generado por el propio código

![chart](assets/grafico.svg)

## Cómo ejecutar localmente

Sin dependencias externas. Solo biblioteca estándar. (Python 3, solo biblioteca estándar)

```bash
./bin/ara1002 demo
./bin/ara1002 atlas exemplo/lugares.json
./bin/ara1002 grafico assets/grafico.svg
./bin/ara1002 serve   # http://127.0.0.1:10020
make check
```

## Demo determinista

```text
ARA 1002 — River Atlas (demo, 2026-12-17)
- Foz Serena           mouth       km      0       4 m  Verde
- Nascente do Verde    source      km    128     980 m  Verde
6 places · length 128 km · drop 976 m · gradient 7.62 m/km
```

## Entrada de ejemplo

See [`exemplo/`](exemplo/) — fictional, fixed data (reference date 2026-12-17), fully offline.

## API local

| Method | Route | Description |
|---|---|---|
| GET | `/api/health` | `{"ok":true,"agente":"ara1002","porta":10020}` |
| GET | `/api/demo` | deterministic demo atlas |
| POST | `/api/atlas` | analyze `{"places":[...]}` |

## Pruebas

```bash
make test
make check   # tests + chart byte-for-byte diff + demo + example
```

## Privacidad

Se ejecuta solo en `127.0.0.1`, sin conexión, sin telemetría, sin CDN y sin nube. Tus datos nunca salen de tu máquina. La interfaz es trilingüe (EN por defecto, PT, ES) con la preferencia guardada en `localStorage`.

## Límites honestos

Es un atlas local de los lugares que aportas, con coordenadas ilustrativas en la demo. **No** sustituye la cartografía oficial, las cartas de navegación ni los organismos ambientales.

## Licencia

MIT © 2026 allyxzs. See [LICENSE](LICENSE).
