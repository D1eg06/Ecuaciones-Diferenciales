import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import odeint

# === MODELO: dT/dt = -k(T - Ta) ===
def modelo(T, t, k, Ta):
    return -k * (T - Ta)

# --- Entrada de datos ---
print("=== LEY DE ENFRIAMIENTO DE NEWTON ===")
T0 = float(input("Temperatura inicial T0 (°C): "))
Ta = float(input("Temperatura ambiente Ta (°C): "))
T1 = float(input("Temperatura conocida T(t1) (°C): "))
t1 = float(input("Tiempo t1 en que se midió T1 (min): "))
t_max = float(input("Tiempo máximo a simular (min): "))

# --- Calcular la constante k ---
k = -np.log((T1 - Ta) / (T0 - Ta)) / t1
print(f"\n>> Constante calculada: k = {k:.6f} min⁻¹")

# --- Resolución numérica ---
t = np.linspace(0, t_max, 500)
T_num = odeint(modelo, T0, t, args=(k, Ta)).flatten()

# --- Solución analítica ---
T_ana = Ta + (T0 - Ta) * np.exp(-k * t)

# --- Gráfica ---
fig, ax = plt.subplots(figsize=(9, 5))
ax.plot(t, T_num, 'r-',  lw=2,   label='Solución numérica (odeint)')
ax.plot(t, T_ana, 'b--', lw=1.5,
        label=r'$T(t)=T_a+(T_0-T_a)\,e^{-kt}$')
ax.axhline(Ta, color='gray', ls=':', lw=1.2,
           label=f'$T_a$ = {Ta} °C (equilibrio)')
ax.scatter([0, t1],  [T0, T1], color='red', zorder=5, s=60,
           label='Datos conocidos')
ax.annotate(f'T(0)={T0}°C', (0, T0), textcoords='offset points',
            xytext=(6, 4), fontsize=10)
ax.annotate(f'T({t1})={T1}°C', (t1, T1), textcoords='offset points',
            xytext=(6, -14), fontsize=10)
ax.set_xlabel('Tiempo (min)', fontsize=12)
ax.set_ylabel('Temperatura T(t) (°C)', fontsize=12)
ax.set_title(
    f'Ley de Enfriamiento de Newton  |  '
    f'$T_0$={T0}°C, $T_a$={Ta}°C, k={k:.4f}',
    fontsize=13)
ax.legend(); ax.grid(alpha=0.3)
plt.tight_layout()
plt.savefig('enfriamiento_newton.png', dpi=150)
plt.show()

# --- Resultados ---
T_final = Ta + (T0 - Ta) * np.exp(-k * t_max)
print("\n========== RESULTADOS ==========")
print(f"Constante k       = {k:.6f} min⁻¹")
print(f"Ecuación:  T(t)   = {Ta} + {T0-Ta} · e^(-{k:.4f}t)")
print(f"T en t={t_max} min  = {T_final:.4f} °C")
print(f"Diferencia restante: {abs(T_final - Ta):.4f} °C sobre Ta")
print("================================")