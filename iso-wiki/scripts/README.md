# Scripts (pendientes)

- `compile_wiki.py`: lee `sources/` y regenera las páginas de hechos de `wiki/` con texto
  literal. Con `--sintesis`, llama al LLM local para las síntesis caducadas o ausentes,
  valida que cada nota al pie cite literalmente su página y las guarda como `draft`.
- `kb.py`: `check` (cabeceras obligatorias, notas al pie con fuente), `index` (regenera
  los `index.md`), `stale` (páginas con `stale_after` vencido) y `lint` (enlaces rotos,
  huérfanas, citas que ya no aparecen, síntesis con hash desfasado, identificadores de
  hallazgos sin página).
