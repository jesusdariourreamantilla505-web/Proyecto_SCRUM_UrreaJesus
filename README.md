# Proyecto SCRUM — MotoRápido

## 1. Nombre del proyecto, integrantes y rol de cada uno
- **Proyecto:** Sistema de gestión de órdenes de servicio — Taller MotoRápido (SCRUM)


| Rol | Responsabilidades | Lo asumo yo |
|---|---|---|
| Product Owner (PO) | Representa a Don Hernán, prioriza el backlog, acepta o rechaza historias en Review e incorpora la solicitud de cambio en Refinamiento | Jesús Darío Urrea Mantilla (PO) |
| Scrum Master (SM) | Facilita ceremonias, registra impedimentos, mantiene el tablero de Trello y consolida evidencias | Jesús Darío Urrea Mantilla (SM) |
| Equipo de desarrollo (Dev) | Implementa el incremento en Python, la persistencia en `datos.json` y las pruebas de consola | Jesús Darío Urrea Mantilla (Dev) |

## 2. Enlace al video de YouTube y enlace al tablero
- **Video de sustentación (YouTube público):** [https://youtu.be/vfaTCcg90aA?si=BvXBt4KqJFzpR-EJ]
- **Tablero Kanban (Trello público):** [https://trello.com/b/G8oof3pv/motor%C3%A1pido-sprint-1]

## 3. Cómo ejecutar el programa
- **Requisitos:** Python 3.10+ (solo biblioteca estándar: `json`, `os`, `re`, `datetime`; sin internet, sin GUI y sin bases de datos externas).
- **Ejecutar la aplicación:** `python main.py`
- **Persistencia:** `datos.json` en la raíz del repositorio (se crea o actualiza de forma atómica con archivo temporal + reemplazo al registrar clientes, motos, órdenes o cambiar estados).
- **Flujo cubierto en Sprint 1:** Menú `0`–`5` con `HU-01` (registrar cliente), `HU-02` (registrar moto), `HU-03` (abrir orden y asignar mecánico), `HU-04` (consultar estado por placa) y `HU-05` (cambiar estado de la orden).

## 4. Visión y funcionalidades
### Visión
Para Don Hernán y su hija Laura en el taller MotoRápido, que hoy pierden hojas de control y no saben en qué estado van las motos ni cuánto se facturó, el sistema MotoRápido es un programa de consola en Python con persistencia JSON que registra clientes, motos, órdenes y consultas sin conexión a internet, a diferencia del cuaderno, porque evita pérdidas de información, valida la placa y ofrece mensajes claros.

### Objetivos
- Reemplazar el cuaderno por un registro digital sin pérdida de datos al cerrar.
- Controlar estados (`Recibida → Diagnóstico → Reparación → Lista → Entregada`) y asignación a 3 mecánicos.
- Consultar estado por placa (y base preparada para historial en fases posteriores).
- Definir el alcance de cobros, reportes diarios y permisos por rol para el plan de Sprint 2 / backlog.

### Alcance (no incluye)
- Lenguajes distintos a Python, interfaces gráficas, frameworks o bases de datos.
- Implementar todo el backlog en el código actual (`main.py` cubre Sprint 1: HU-01 a HU-05; Sprint 2 queda planificado).
- Funciones no solicitadas (login con contraseña, integración con WhatsApp, facturas impresas, inventario completo).

### Funcionalidades (F1–F12)
| ID | Funcionalidad | Fuente (entrevista) | Estado en Sprint 1 |
|---|---|---|---|
| F1 | Registrar cliente (nombre, cédula, celular) | Datos del cliente | Implementada (HU-01) |
| F2 | Registrar moto (`ABC12D`, sin duplicados, marca, modelo, km) | Datos de la moto y validación | Implementada (HU-02) |
| F3 | Abrir orden y asignar 1 de 3 mecánicos | Asignación en mostrador | Implementada (HU-03) |
| F4 | Controlar estados de la orden | Flujo de 5 estados | Implementada (HU-05) |
| F5 | Consultar estado por placa | Respuesta a «¿Ya está mi moto?» | Implementada (HU-04) |
| F6 | Registrar repuestos (cantidad y precio) y mano de obra | Cobro | Planificada (Sprint 2) |
| F7 | Calcular total de la orden | Total a cobrar | Planificada (Sprint 2) |
| F8 | Consultar historial por placa | Visitas anteriores | Backlog futuro |
| F9 | Reporte diario (entraron, entregadas, facturado) | Cierre del día | Backlog futuro |
| F10 | Listar motos >3 días sin estar listas | Control de retrasos | Backlog futuro |
| F11 | Permisos por rol (Laura, mecánicos, Don Hernán) | Restricciones de la entrevista | Planificada (Sprint 2) |
| F12 | Operación sin internet, JSON y mensajes claros | Computador del taller | Implementada |

## 5. Product Backlog priorizado
### Épicas
- **E1:** Recepción de motos
- **E2:** Órdenes de servicio
- **E3:** Consulta y seguimiento
- **E4:** Cobro
- **E5:** Reportes y control

### Tabla resumen priorizada
| Orden | ID | Historia | Épica | Prioridad | Puntos | Sprint |
|---|---|---|---|---|---|---|
| 1 | HU-01 | Registrar cliente | E1 | Alta | 2 | Sprint 1 |
| 2 | HU-02 | Registrar moto con placa válida | E1 | Alta | 5 | Sprint 1 |
| 3 | HU-03 | Abrir orden y asignar mecánico | E2 | Alta | 5 | Sprint 1 |
| 4 | HU-04 | Consultar estado por placa | E3 | Alta | 3 | Sprint 1 |
| 5 | HU-05 | Cambiar estado de la orden | E2 | Alta | 3 | Sprint 1 |
| 6 | HU-10 | Permisos por rol (sin contraseñas) | E5 | Media | 5 | Sprint 2 (planificado) |
| 7 | HU-06 | Registrar repuestos | E4 | Media | 5 | Sprint 2 (planificado) |
| 8 | HU-07 | Calcular total | E4 | Media | 3 | Sprint 2 (planificado) |
| 9 | HU-08 | Historial por placa | E3 | Media | 5 | Backlog futuro |
| 10 | HU-09 | Reporte del día | E5 | Media | 5 | Backlog futuro |
| 11 | HU-11 | Motos atrasadas >3 días | E5 | Media | 3 | Backlog futuro |

*(Nota: la solicitud de cambio para mostrar el celular al pasar una moto a `Lista` se incorpora como **HU-12** y **F13** únicamente en la Sección 7.)*

### Historias de usuario
- **HU-01 — Registrar cliente (E1 · Alta · 2 pts · Sprint 1):** Como recepcionista (Laura), quiero registrar cliente con nombre, cédula y celular sin duplicados. Criterios: rechazar vacíos o no numéricos con **mensajes claros**, **funcionar sin internet**, **no perder información** en `datos.json`.
- **HU-02 — Registrar moto (E1 · Alta · 5 pts · Sprint 1):** Como recepcionista (Laura), quiero registrar moto asociada a cliente con **placa válida** (`ABC12D`, normalizada a mayúsculas), sin duplicados y km ≥ 0, **sin internet**, **sin perder información** y con **mensajes claros**.
- **HU-03 — Abrir orden y asignar mecánico (E2 · Alta · 5 pts · Sprint 1):** Como recepcionista (Laura), quiero abrir orden con falla y asignar 1 de los 3 mecánicos en estado `Recibida` con fecha, avisando si ya existe orden abierta, **sin internet**, **sin perder información** y con **mensajes claros**.
- **HU-04 — Consultar estado por placa (E3 · Alta · 3 pts · Sprint 1):** Como recepcionista (Laura), quiero consultar estado actual, mecánico, fecha y falla por placa (**validando placa**), **sin internet**, **sin perder información** y con **mensajes claros**.
- **HU-05 — Cambiar estado de la orden (E2 · Alta · 3 pts · Sprint 1):** Como mecánico, quiero avanzar en orden `Recibida → Diagnóstico → Reparación → Lista → Entregada` guardando fecha/hora y bloqueando saltos/retrocesos con **mensajes claros**, **sin internet** y **sin perder información**.
- **HU-06 — Registrar repuestos (E4 · Media · 5 pts · Sprint 2):** Validar cantidades y precios positivos, **sin internet**, **sin perder información**, **mensajes claros**.
- **HU-07 — Calcular total (E4 · Media · 3 pts · Sprint 2):** Desglosar mano de obra y repuestos, **sin internet**, **sin perder información**, **mensajes claros**.
- **HU-08 — Historial por placa (E3 · Media · 5 pts · Backlog futuro):** Listar órdenes previas con **validación de placa**, **sin internet**, **sin perder información**.
- **HU-09 — Reporte del día (E5 · Media · 5 pts · Backlog futuro):** Mostrar motos que entraron, entregadas y facturado del día, **sin internet**, **sin perder información**.
- **HU-10 — Permisos por rol (E5 · Media · 5 pts · Sprint 2):** Separar vistas sin contraseñas con **mensajes claros**, **sin internet**, **sin perder información**.
- **HU-11 — Motos atrasadas >3 días (E5 · Media · 3 pts · Backlog futuro):** Listar órdenes no listas con antigüedad > 3 días, **sin internet**, **sin perder información**.

### Definition of Done (DoD)
- Ejecuta con `python main.py` sin errores.
- Cumple los criterios de aceptación de la historia.
- Persiste en `datos.json` al cerrar y reabrir.
- Entrega mensajes claros en español.
- Tiene commit en `main` y aceptación del PO en la Review.

## 6. Sprint 1: Planning, Sprint Backlog, Dailies, Review, Retrospectiva y métricas
### Sprint Planning
- **Fecha y hora:** 17-dic-2026, 23:47 (ejecución individual extemporánea).
- **Objetivo del Sprint 1:** Permitir el registro de clientes y motos, apertura de órdenes con asignación de mecánico, consulta por placa y avance secuencial de estados con persistencia en `datos.json`.
- **Compromiso:** HU-01 (2), HU-02 (5), HU-03 (5), HU-04 (3), HU-05 (3) — Total: 18 puntos.

### Sprint Backlog
| Historia | Tarea | Responsable | Horas est. |
|---|---|---|---|
| HU-01 / HU-02 | Carga/guardado atómico en `datos.json` y validaciones | Dev (Jesús) | 2 |
| HU-01 / HU-02 | Registro de clientes y motos sin duplicados (`ABC12D`) | Dev (Jesús) | 2 |
| HU-03 / HU-04 / HU-05 | Órdenes, mecánicos, consulta y máquina de estados | Dev (Jesús) | 3 |
| Transversal | Tablero Trello, `README.md` y capturas en `evidencias/` | SM (Jesús) | 1.5 |

### Daily Standups
| Día | Rol | Qué hice | Qué haré | Impedimentos |
|---|---|---|---|---|
| Daily 1 | PO / SM / Dev | Inicialicé el repo, `datos.json` y la estructura base de `README.md` | Definir backlog HU-01..11 y preparar tablero Trello | Trabajo en solitario; compensado con commits frecuentes |
| Daily 2 | PO / SM / Dev | Completé `main.py` con HU-01..05 y validaciones de consola | Verificar flujos en terminal y capturar estado intermedio | Evitar duplicados de órdenes abiertas sin bloquear casos válidos |
| Daily 3 | PO / SM / Dev | Consolidé el `README.md` completo y preparé evidencias | Grabar sustentación, subir enlaces y cerrar Sprint 1 | Entrega fuera de la fecha original del enunciado |

### Sprint Review
- **HU-01 (2 pts):** Aceptada por el PO.
- **HU-02 (5 pts):** Aceptada por el PO.
- **HU-03 (5 pts):** Aceptada por el PO.
- **HU-04 (3 pts):** Aceptada por el PO.
- **HU-05 (3 pts):** Aceptada por el PO.
- **Observación:** Incremento funcional en consola con persistencia JSON verificado.

### Retrospectiva y métricas
- **Continuar:** Commits en primera persona a `main`, validaciones estrictas de entrada y guardado atómico.
- **Comenzar:** Capturar evidencias del tablero y pruebas en paralelo al avance del código.
- **Dejar de hacer:** Dejar la documentación y el `README.md` para el cierre.
- **Acción concreta:** Verificar rutas relativas de `evidencias/*.png` y enlaces públicos antes de publicar el video.
- **Métricas Sprint 1:** Comprometidos: 18 pts · Completados: 18 pts · Velocidad: 18 pts · Tasa de terminado: 100%.

## 7. Refinamiento con la solicitud de cambio y planificación del Sprint 2
- **Solicitud de cambio:** Al cambiar una moto a estado `Lista`, mostrar en consola el teléfono del cliente para que Laura pueda llamarlo de inmediato.
- **Nueva funcionalidad y historia:** **F13** (mostrar celular del cliente al pasar a `Lista`) · **HU-12** (E3, prioridad Alta, 2 pts).
- **Repriorización tras Review:** HU-12 (Alta, 2 pts) → HU-10 (Alta, 5 pts) → HU-06 (Media, 5 pts) → HU-07 (Media, 3 pts).
- **Planificación Sprint 2 (sin implementar en `main.py`):** Comprometer HU-12 (2), HU-10 (5), HU-06 (5) y HU-07 (3) — Total estimado: 15 pts.

## 8. Capturas del tablero y de los Dailies
- Inicio: `evidencias/tablero_inicio.png`
- Mitad: `evidencias/tablero_mitad.png`
- Final: `evidencias/tablero_final.png`
- Daily 1: `evidencias/daily_1.png`
- Daily 2: `evidencias/daily_2.png`
- Daily 3: `evidencias/daily_3.png`
- Solicitud de cambio: `evidencias/solicitud_cambio.png`

## 9. Transcripción completa del video
- `[00:00] Jesús Darío Urrea Mantilla (PO/SM/Dev):` Presentación del proyecto MotoRápido en modo individual y contexto de ejecución.
- `[01:15] Jesús Darío Urrea Mantilla (PO):` Explicación de la visión, F1–F12 y priorización del Product Backlog (HU-01 a HU-11).
- `[03:00] Jesús Darío Urrea Mantilla (SM):` Recorrido por el tablero Trello, Sprint Planning, Dailies y evidencias en `evidencias/`.
- `[05:00] Jesús Darío Urrea Mantilla (Dev):` Demostración en consola de `python main.py` (HU-01 a HU-05) y persistencia en `datos.json`.
- `[08:00] Jesús Darío Urrea Mantilla (PO/SM):` Cierre de Review, métricas del Sprint 1, solicitud de cambio (HU-12 / F13) y planificación del Sprint 2.
