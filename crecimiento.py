import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import odeint

# === MODELO: dP/dt = r * P ===
def modelo(P, t, r):
    return r * P

# --- Entrada de datos ---
print("=== CRECIMIENTO POBLACIONAL - MODELO DE MALTHUS ===")
P0 = float(input("Población inicial P0: "))
r  = float(input("Tasa de crecimiento r (ej. 0.03 para 3%): "))
t_max = float(input("Tiempo máximo a simular (años): "))

# --- Resolución numérica ---
t = np.linspace(0, t_max, 500)
P_num = odeint(modelo, P0, t, args=(r,)).flatten()

# --- Solución analítica ---
P_ana = P0 * np.exp(r * t)

# --- Gráfica ---
fig, ax = plt.subplots(figsize=(9, 5))
ax.plot(t, P_num, 'b-',  lw=2,   label='Solución numérica (odeint)')
ax.plot(t, P_ana, 'r--', lw=1.5, label=r'$P(t)=P_0 \cdot e^{rt}$')
ax.set_xlabel('Tiempo (años)', fontsize=12)
ax.set_ylabel('Población P(t)', fontsize=12)
ax.set_title(f'Crecimiento Poblacional  |  $P_0$={P0}, $r$={r}', fontsize=13)
ax.legend(); ax.grid(alpha=0.3)
plt.tight_layout()
plt.savefig('crecimiento_poblacional.png', dpi=150)
plt.show()

# --- Resultados ---
print("\n========== RESULTADOS ==========")
print(f"Ecuación solución:  P(t) = {P0} · e^({r}t)")
print(f"Población en t={t_max}: {P0 * np.exp(r * t_max):,.2f} individuos")
if r > 0:
    t2 = np.log(2) / r
    print(f"Tiempo de duplicación: {t2:.4f} años")
elif r < 0:
    t2 = np.log(2) / abs(r)
    print(f"Tiempo de reducción a la mitad: {t2:.4f} años")
print("================================")