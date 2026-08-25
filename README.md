# AI 02: Agrawal, Gans & Goldfarb

Repositorio semanal sobre Agrawal, Gans y Goldfarb (2025), *The Economics of Bicycles for the Mind*, NBER Working Paper 34034. Es un working paper no arbitrado.

## Pregunta del paper

El paper estudia cómo una herramienta cognitiva cambia el esfuerzo, la productividad y la desigualdad cuando las personas tienen distinta habilidad y distinto juicio.

El mecanismo central es la sustitución de esfuerzo. La herramienta mejora la tecnología y reduce el beneficio marginal del esfuerzo humano. Por eso el agente puede producir más con menos esfuerzo.

## Problema del agente

Después de identificar una oportunidad, el agente elige $e_t\geq0$:

\[
e_t^*(\theta)\in\arg\max_{e_t\geq0}M(e_t;\theta),\qquad
M(e_t;\theta)=\alpha\Delta p(se_t;\theta)-c(e_t;\theta).
\]

La condición de primer orden para una solución interior es

\[
s\alpha\Delta p'(se_t^*;\theta)=c'(e_t^*;\theta).
\]

$s$ es habilidad de implementación, $\alpha$ es juicio sobre el payoff, $\Delta$ es el valor de una mejora, $\gamma(t)$ es la probabilidad de encontrar otra oportunidad y $\delta$ es el factor de descuento. El modelo supone que $p$ es creciente y débilmente cóncava, mientras que $c$ es creciente y débilmente convexa.

## Resultados

La Proposición 1 dice que la herramienta reduce el esfuerzo óptimo, que ese esfuerzo no cambia entre períodos y que el valor esperado aumenta.

La Proposición 2 expresa el beneficio de adoptar como

\[
V_0(1)-V_0(0)=\Gamma[M(e^*(1);1)-M(e^*(0);0)]>0,
\quad
\Gamma=\sum_{t=0}^{\infty}\left(\prod_{i=0}^{t}\gamma(i)\right)\delta^t.
\]

El efecto del juicio de payoff $\alpha$ sólo es no negativo si la probabilidad de éxito evaluada en cada óptimo no cae con la herramienta. El efecto de la habilidad $s$ es negativo cuando habilidad y herramienta son sustitutas.

Para la Proposición 3, el paper usa $p(se;\theta)=\sqrt{se+\theta}$, $c(e)=e$ y $\Gamma=\gamma_0/(1-\delta\gamma)$. Así obtiene

\[
V(\theta)=\Gamma\left(\frac{\alpha^2\Delta^2s}{4}+\frac{\theta}{s}\right).
\]

El paper afirma que $\operatorname{Var}[V(\theta)]$ tiene forma de U si

\[
\frac{E[\Gamma^2]}{E[\Gamma]^2}<\mu_sE[1/s].
\]

Mi revisión encuentra una condición faltante. Esa desigualdad garantiza una pendiente negativa en $\theta=0$ y un mínimo único $\theta^*>0$. Para asegurar que la pendiente ya sea positiva en $\theta=1$ también se necesita $\theta^*<1$.

La varianza del beneficio individual es otro objeto:

\[
\operatorname{Var}[V(\theta)-V(0)]
=\theta^2\operatorname{Var}(\Gamma/s).
\]

Esta varianza aumenta con $\theta$ y no tiene forma de U.

## Archivos

- notes/propositions.md contiene las proposiciones y la revisión de supuestos.
- analysis/variance_check.py reproduce el contraejemplo.
- prompts.md conserva los prompts y respuestas usados.
- presentation.tex y presentation.pdf contienen la exposición.
- hand/ contiene las instrucciones para la comprobación manuscrita.

Falta añadir una foto real como hand/derivacion.jpg. La foto debe mostrar la derivación de la pendiente de la varianza y la condición necesaria para evaluar el signo en $\theta=1$.

Referencia: Agrawal, A., Gans, J. y Goldfarb, A. (2025). *The Economics of Bicycles for the Mind*. NBER Working Paper 34034. https://doi.org/10.3386/w34034
