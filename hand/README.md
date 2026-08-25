# Comprobación manuscrita pendiente

La entrega necesita una foto real hecha por el estudiante. No se incluye una imagen generada por IA.

## Derivación sugerida para `derivacion.jpg`

Escribe a mano, con tus propias palabras, estas ideas y verifica cada igualdad:

1. $V(\theta)=H+\theta Z$, con $H=\Gamma\alpha^2\Delta^2s/4$ y $Z=\Gamma/s$.
2. $\operatorname{Var}(H+\theta Z)=\operatorname{Var}(H)+2\theta\operatorname{Cov}(H,Z)+\theta^2\operatorname{Var}(Z)$.
3. Deriva respecto de $\theta$: $2\operatorname{Cov}(H,Z)+2\theta\operatorname{Var}(Z)$.
4. Usa la condición (30) para mostrar que el intercepto es negativo.
5. Resuelve $\theta^*=-\operatorname{Cov}(H,Z)/\operatorname{Var}(Z)$.
6. Anota el veredicto: (30) implica $\theta^*>0$, pero para que la pendiente sea positiva en $\theta=1$ hace falta además $\theta^*<1$.
7. Si cabe, agrega el contraejemplo $\Gamma=\alpha=1$, $\Delta=3$, $s\in\{0.9,1.1\}$: satisface (30) pero da $\theta^*\approx2.228$.

Después:

1. Toma una foto legible y guárdala exactamente como `hand/derivacion.jpg`.
2. Recompila `presentation.tex`; la diapositiva 4 detectará la foto automáticamente.
3. Cambia en el README la advertencia pendiente por: “La foto muestra la derivación de la pendiente de la varianza, el punto de giro y la condición omitida para evaluar el signo en $\theta=1$.”
