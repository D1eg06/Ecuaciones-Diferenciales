import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import odeint

# === MODELO: dQ/dt ===
def modelo(Q, t, rin, Cin, rout, V):
    return rin * Cin - (rout / V) * Q

print("=== MEZCLAS Y DILUCIÓN EN TANQUE ===")

# --- Entrada de datos ---
V   = float(input("Volumen del tanque V (L): "))
Q0  = float(input("Cantidad inicial de sal Q0 (kg): "))
rin = float(input("Flujo de entrada rin (L/min): "))
Cin = float(input("Concentración de entrada Cin (kg/L): "))
rout= float(input("Flujo de salida rout (L/min): "))
t_max = float(input("Tiempo máximo a simular (min): "))

# --- Resolución numérica ---
t = np.linspace(0, t_max, 500)
Q_num = odeint(modelo, Q0, t, args=(rin, Cin, rout, V)).flatten()

# --- Solución analítica ---
k = rout / V
Q_eq = (rin * Cin) / k
Q_ana = Q_eq + (Q0 - Q_eq) * np.exp(-k * t)

# --- Gráfica ---
fig, ax = plt.subplots(figsize=(9, 5))
ax.plot(t, Q_num, 'b-', lw=2, label='Solución numérica (odeint)')
ax.plot(t, Q_ana, 'r--', lw=1.5,
        label=r'$Q(t)=Q_{eq}+(Q_0-Q_{eq})e^{-kt}$')

ax.axhline(Q_eq, color='gray', ls=':', lw=1.2,
           label=f'Equilibrio $Q_{{eq}}$ = {Q_eq:.2f} kg')

ax.set_xlabel('Tiempo (min)', fontsize=12)
ax.set_ylabel('Cantidad de sal Q(t) (kg)', fontsize=12)
ax.set_title('Mezclas y Dilución en Tanque', fontsize=13)
ax.legend(); ax.grid(alpha=0.3)

plt.tight_layout()
plt.savefig('mezclas_dilucion.png', dpi=150)
plt.show()

# --- Resultados ---
print("\n========== RESULTADOS ==========")
print(f"Constante k = {k:.4f}")
print(f"Cantidad de equilibrio Qeq = {Q_eq:.4f} kg")
print(f"Q en t={t_max} min = {Q_ana[-1]:.4f} kg")
print("================================")