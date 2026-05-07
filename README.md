# Modelos de Ecuaciones Diferenciales Ordinarias

Colección de tres scripts en Python que resuelven y visualizan modelos clásicos de EDOs de primer orden, comparando la **solución numérica** (mediante `odeint`) con la **solución analítica** exacta.

---

## Requisitos

```bash
pip install numpy matplotlib scipy
```

---

## Scripts incluidos

### 1. `crecimiento.py` — Crecimiento Poblacional (Modelo de Malthus)

**Modelo:** `dP/dt = r · P`

**Solución analítica:** `P(t) = P₀ · eʳᵗ`

Simula el crecimiento (o decaimiento) exponencial de una población dado una tasa constante `r`.

**Parámetros de entrada:**
| Parámetro | Descripción |
|-----------|-------------|
| `P0` | Población inicial |
| `r` | Tasa de crecimiento (ej. `0.03` para 3%) |
| `t_max` | Tiempo máximo a simular (años) |

**Salidas:**
- Gráfica comparativa numérica vs. analítica
- Ecuación de la solución
- Población en `t = t_max`
- Tiempo de duplicación (si `r > 0`) o de reducción a la mitad (si `r < 0`)
- Imagen guardada: `crecimiento_poblacional.png`

---

### 2. `ley_de_enfriamiento.py` — Ley de Enfriamiento de Newton

**Modelo:** `dT/dt = -k(T - Tₐ)`

**Solución analítica:** `T(t) = Tₐ + (T₀ - Tₐ) · e^(-kt)`

Modela el enfriamiento (o calentamiento) de un objeto hacia la temperatura ambiente. La constante `k` se calcula automáticamente a partir de una medición conocida `T(t₁)`.

**Parámetros de entrada:**
| Parámetro | Descripción |
|-----------|-------------|
| `T0` | Temperatura inicial (°C) |
| `Ta` | Temperatura ambiente (°C) |
| `T1` | Temperatura medida en `t₁` (°C) |
| `t1` | Instante de la medición (min) |
| `t_max` | Tiempo máximo a simular (min) |

**Salidas:**
- Constante `k` calculada automáticamente
- Gráfica con los datos conocidos marcados
- Temperatura en `t = t_max`
- Diferencia restante respecto a `Tₐ`
- Imagen guardada: `enfriamiento_newton.png`

---

### 3. `mezclas_dilucion.py` — Mezclas y Dilución en Tanque

**Modelo:** `dQ/dt = rᵢₙ · Cᵢₙ - (rₒᵤₜ / V) · Q`

**Solución analítica:** `Q(t) = Qₑq + (Q₀ - Qₑq) · e^(-kt)`

Simula la cantidad de sal (u otra sustancia) en un tanque de mezcla bien agitado, con flujos de entrada y salida constantes.

**Parámetros de entrada:**
| Parámetro | Descripción |
|-----------|-------------|
| `V` | Volumen del tanque (L) |
| `Q0` | Cantidad inicial de sal (kg) |
| `rin` | Flujo de entrada (L/min) |
| `Cin` | Concentración de entrada (kg/L) |
| `rout` | Flujo de salida (L/min) |
| `t_max` | Tiempo máximo a simular (min) |

**Salidas:**
- Constante `k = rout / V`
- Cantidad de equilibrio `Qₑq = (rᵢₙ · Cᵢₙ) / k`
- Gráfica con la línea de equilibrio
- Cantidad de sal en `t = t_max`
- Imagen guardada: `mezclas_dilucion.png`

---

## Uso

Cada script se ejecuta de forma independiente desde la terminal:

```bash
python crecimiento.py
python ley_de_enfriamiento.py
python mezclas_dilucion.py
```

Al ejecutarse, cada uno solicita los parámetros por consola, genera una gráfica interactiva y la guarda como imagen `.png` en el directorio actual.

---

## Estructura de cada script

```
1. Definición del modelo (función de la EDO)
2. Entrada de datos por consola
3. Resolución numérica con scipy.integrate.odeint
4. Cálculo de la solución analítica exacta
5. Generación y guardado de la gráfica
6. Impresión de resultados en consola
```

---

## Archivos generados

| Script | Imagen de salida |
|--------|-----------------|
| `crecimiento.py` | `crecimiento_poblacional.png` |
| `ley_de_enfriamiento.py` | `enfriamiento_newton.png` |
| `mezclas_dilucion.py` | `mezclas_dilucion.png` |