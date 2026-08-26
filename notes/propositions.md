# Notas de lectura y auditoría

Estas notas distinguen tres niveles: lo que el paper afirma, lo que se deriva de sus ecuaciones y lo que requiere una condición adicional. La fuente primaria es la versión NBER w34034 (julio de 2025), especialmente las páginas 12 a 20 y el apéndice A.

## 1. Modelo base

En cada período $t=0,1,\ldots$, el agente detecta una oportunidad con probabilidad $\gamma(t)$. Condicional a detectarla, elige esfuerzo $e_t\geq0$ y obtiene

```math
M(e_t;\theta)=\alpha\Delta p(se_t;\theta)-c(e_t;\theta).
```

Supuestos base: $\delta\in[0,1]$, $s\in(0,1]$, $\Delta>0$, $p\in[0,1]$ creciente y débilmente cóncava en su primer argumento, y $c$ creciente y débilmente convexa. Para una solución interior,

```math
s\alpha\Delta p'(se_t^*;\theta)=c'(e_t^*;\theta).
```

El valor desde cero es

```math
V_0(\theta)=\sum_{t=0}^{\infty}
\left(\prod_{i=0}^{t}\gamma(i)\right)\delta^tM(e_t^*(\theta);\theta).
```

Si $\gamma(0)=\gamma_0$ y $\gamma(t)=\gamma$ para $t>0$, con $\delta\gamma<1$, la suma geométrica da $V_0(\theta)=\gamma_0M(e^*(\theta);\theta)/(1-\delta\gamma)$.

## 2. Proposición 1: esfuerzo y producto

Definición usada: si $\theta'>\theta$, una herramienta cognitiva cumple

1. $p(se;\theta')\geq p(se;\theta)$ y $c(e;\theta')\leq c(e;\theta)$ para todo $e$;
2. $p'(se;\theta)/c'(e;\theta)$ disminuye estrictamente en $\theta$, para $e>0$.

Al pasar de $\theta=0$ a $\theta=1$, el paper afirma:

1. $e_t^{\ast}(1)<e_t^{\ast}(0)$ para todo $t$;
2. $e_t^{\ast}(\theta)=e^{\ast}(\theta)$ para todo $t$;
3. aumenta la calidad esperada $V_0$.

La segunda parte se debe a que, una vez detectada la oportunidad, ni $M$ ni sus restricciones dependen de $t$. La primera usa la caída estricta del cociente marginal. La tercera usa dominancia: la herramienta eleva débilmente $p$ y reduce débilmente $c$ para cualquier esfuerzo, aunque para un aumento estricto hacen falta desigualdad estricta en algún punto relevante y peso positivo de oportunidades. El enunciado impreso escribe $V_0(\theta)>V_0(0)$ aunque describe el cambio $0\to1$; se interpreta como $V_0(1)>V_0(0)$.

## 3. Proposición 2: impulsores de adopción

Defina

```math
\Gamma=\sum_{t=0}^{\infty}\left(\prod_{i=0}^{t}\gamma(i)\right)\delta^t.
```

Entonces el paper enuncia:

1. **Oportunidades:** $V_0(1)-V_0(0)=\Gamma[M(e^{\ast}(1);1)-M(e^{\ast}(0);0)]>0$.
2. **Juicio de payoff:** por el teorema de la envolvente,
   ```math
   \frac{\partial[V_0(1)-V_0(0)]}{\partial\alpha}
   =\Gamma\Delta[p(se^*(1);1)-p(se^*(0);0)].
   ```
   El signo es no negativo sólo cuando la probabilidad de éxito evaluada en cada óptimo no cae al adoptar. El efecto tecnológico directo es positivo, pero la reducción de esfuerzo actúa en sentido contrario.
3. **Habilidad de implementación:** el paper reporta signo negativo si herramienta y habilidad son sustitutas, $\partial^2p/(\partial s\partial\theta)<0$.
4. **Temprano frente a tarde:** el enunciado presenta una razón de derivadas y concluye que oportunidades tempranas pesan más por descuento.

### Salvedad sobre la parte 4

El propio apéndice matiza la conclusión: para una secuencia general, la importancia relativa depende tanto de $\delta$ como de todos los $\gamma(i)$. La conclusión limpia “temprano pesa más” se obtiene en el caso $\gamma(t)=\gamma$ para $t\geq1$, $\delta\gamma<1$. Además, al derivar $\Gamma$ respecto de $\gamma(t)$, el término $\gamma(t)$ desaparece de cada producto, pero permanecen todos los horizontes $k\geq t$; una fórmula con un único producto hasta $t$ no representa por sí sola la derivada completa.

## 4. Proposición 3: qué varianza y bajo qué condiciones

El paper impone $p(se;\theta)=\sqrt{se+\theta}$, $c(e)=e$, $\gamma(0)=\gamma_0$, $\gamma(t)=\gamma$ para $t>0$, $\delta\gamma<1$, y heterogeneidad independiente en $\alpha,\gamma_0,\gamma,s$, con soporte positivo, medias $\mu_i$, varianzas $\sigma_i^2$ y $\mu_i>3\sigma_i$. También requiere solución interior. La condición exacta derivada de $e^*(\theta)>0$ es

```math
\theta<\frac{\alpha^2\Delta^2s^2}{4};
```

para cubrir todo $\theta\in[0,1]$, basta exigir $\Delta>2/(\alpha s)$ para cada agente.

Con $\Gamma=\gamma_0/(1-\delta\gamma)$,

```math
V(\theta)=H+\theta Z,\qquad
H=\Gamma\frac{\alpha^2\Delta^2s}{4},\qquad
Z=\frac{\Gamma}{s}.
```

Por tanto,

```math
\frac{d\mathrm{Var}[V(\theta)]}{d\theta}
=2\mathrm{Cov}(H,Z)+2\theta\mathrm{Var}(Z)
=a_0+2\theta\mathrm{Var}(\Gamma/s),
```

donde, usando independencia,

```math
a_0=\frac{\Delta^2}{2}E[\alpha^2]
\left(E[\Gamma^2]-E[\Gamma]^2\mu_sE[1/s]\right).
```

La condición (30),

```math
\frac{E[\Gamma^2]}{E[\Gamma]^2}<\mu_sE[1/s],
```

equivale a $a_0<0$. Como la segunda derivada es $2\mathrm{Var}(\Gamma/s)>0$, hay un único mínimo positivo

```math
\theta^*=\frac{\Delta^2E[\alpha^2]}{4}
\frac{E[\Gamma]^2\mu_sE[1/s]-E[\Gamma^2]}
{\mathrm{Var}(\Gamma/s)}.
```

Esto prueba forma U en $\theta\in[0,\infty)$, pero **no** prueba por sí solo la segunda desigualdad de (32), $d\mathrm{Var}(V)/d\theta|_{\theta=1}>0$. Para esa afirmación hace falta además $\theta^*<1$, equivalente a $a_0+2\mathrm{Var}(\Gamma/s)>0$.

### Contraejemplo a la pendiente positiva en 1

Tome $\Gamma=1$, $\alpha=1$, $\Delta=3$, y $s\in\{0.9,1.1\}$ con probabilidad $1/2$. Se cumplen soporte positivo, independencia, $\mu_s=1>3\sigma_s=0.3$, interioridad hasta $\theta=1$, y (30), porque

```math
1<\mu_sE[1/s]=100/99.
```

Sin embargo,

```math
\mathrm{Var}(1/s)=100/9801,\qquad
\theta^*=9801/4400\approx2.228>1,
```

por lo que la pendiente en $\theta=1$ todavía es negativa. El script del repositorio reproduce los números.

## 5. El objeto distinto: beneficio individual

El beneficio de pasar de una herramienta base 0 a calidad $\theta$ es

```math
B(\theta)=V(\theta)-V(0)=\theta\frac{\Gamma}{s}.
```

Luego

```math
\mathrm{Var}[B(\theta)]=\theta^2\mathrm{Var}(\Gamma/s),
\qquad
\frac{d}{d\theta}\mathrm{Var}[B(\theta)]
=2\theta\mathrm{Var}(\Gamma/s)\geq0.
```

Conclusión: la forma U corresponde a la varianza transversal del **nivel** $V(\theta)$ respecto de la calidad $\theta$, bajo (30). No corresponde a la varianza del beneficio individual, que es monótona.
