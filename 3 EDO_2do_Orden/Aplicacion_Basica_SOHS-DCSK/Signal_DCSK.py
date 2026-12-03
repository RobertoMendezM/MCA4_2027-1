# -*- coding: utf-8 -*-
"""
 Señal caótica s(t) simulada con,
"orthogonal sinusoidal carriers rather than using the time
delay"
(portadoras sinusoidales ortogonales en lugar de utilizar el retardo de 
tiempo)


Clase: MCA4

Tema: EDO de 2do Orden

Objetivo: Versión parcial y muy simplificada del Modelo
          SOHS-DCSK que se utiliza en la señal de redes 
           inalámbricas.

Referencia:
  C. Bai, H.-P. Ren, and C. Grebogi,
 ``Experimental Phase Separation Differential Chaos Shift 
  Keying Wireless Communication Based on Matched Filter,''
  IEEE Access, vol. 7, pp. 25274--25287, 2019.


Qué se observa al ejecutarlo:

• En la gráfica 1: La señal caótica cambia de polaridad cada segundo según 
   los bits LP (+1, -1, +1, -1).
• En las gráficas 2 y 3: 
  Verás cómo la envolvente caótica moldea la amplitud de las ondas rápidas 
  de \(20\text{ Hz}\), y cómo en el segundo t = 2s la señal roja 
   (información) invierte su fase respecto a la azul cuando el bit HP 
   cambia de +1 a -1.
• En la gráfica 4: 
   Ambas señales se suman en una sola onda compuesta lista 
  para enviarse por el canal.


Software:
    Python 3.15.2
    IDE Spyder 6.1.8

Editor:   Roberto Méndez Méndez
Apoyo de: Gemini
fecha: 24 Nov 2026

"""

import numpy as np
import matplotlib.pyplot as plt

# Parámetros de simulación
fs = 1000              # Frecuencia de muestreo (Hz)
Tb = 1                 # Duración de cada bit (s)
fc = 20                # Frecuencia de las portadoras ortogonales (Hz)
N_bits = 4             # Número de bits a simular
t = np.arange(0, N_bits * Tb, 1/fs)

# Secuencia de bits de ejemplo (+1 o -1)
bits_LP = np.array([1, -1, 1, -1])   # Bits de Baja Prioridad (LP)
bits_HP = np.array([1, 1, -1, -1])   # Bits de Alta Prioridad (HP)

# 1. Generar señal caótica base (Mapa Logístico: x_{n+1} = 1 - 2*x_n^2)
x_chaos = np.zeros_like(t)
x_chaos[0] = 0.4  # Condición inicial
for i in range(1, len(t)):
    x_chaos[i] = 1 - 2 * (x_chaos[i-1]**2)

# Expandir los bits al tamaño del vector de tiempo y modular
LP_wave = np.repeat(bits_LP, fs * Tb)
HP_wave = np.repeat(bits_HP, fs * Tb)

x_LP = x_chaos * LP_wave  # Señal caótica portando información LP

# 2. Portadoras sinusoidales ortogonales
carrier_ref = np.cos(2 * np.pi * fc * t)   # Portadora 1 (Referencia)
carrier_data = np.sin(2 * np.pi * fc * t)  # Portadora 2 (Datos HP)

# 3. Ramas de Referencia y de Información
sig_ref = x_LP * carrier_ref
sig_info = (x_LP * HP_wave) * carrier_data

# 4. Señal Final Transmitida s(t)
s_t = sig_ref + sig_info

# --- Gráficas ---
fig, axs = plt.subplots(4, 1, figsize=(10, 8), sharex=True)

axs[0].plot(t, x_LP, color='black', linewidth=0.8)
axs[0].set_title('1. Señal Caótica con bits LP: $x_{LP}(t)$  [Bits LP: +1, -1, +1, -1]')
axs[0].grid(True, alpha=0.4)

axs[1].plot(t, sig_ref, color='tab:blue', linewidth=0.8)
axs[1].set_title('2. Señal de Referencia: $x_{LP}(t) \cdot \cos(2\pi f_c t)$')
axs[1].grid(True, alpha=0.4)

axs[2].plot(t, sig_info, color='tab:red', linewidth=0.8)
axs[2].set_title( r"3. Señal Portadora de Información: $x_{LP}(t) \cdot b_{HP}"  
                 r"\cdot \sin(2\pi f_c t)$  [Bits HP: +1, +1, -1, -1]")
axs[2].grid(True, alpha=0.4)

axs[3].plot(t, s_t, color='purple', linewidth=0.8)
axs[3].set_title('4. Señal Final Transmitida $s(t)$ (Suma de ambas ramas)')
axs[3].set_xlabel('Tiempo (s)')
axs[3].grid(True, alpha=0.4)

for ax in axs:
    ax.set_ylabel('Amplitud')

plt.tight_layout()
plt.show()
