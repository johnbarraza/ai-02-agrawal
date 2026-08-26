"""Reproduce the variance audit for Proposition 3 using only stdlib."""

from fractions import Fraction


def mean(values):
    return sum(values, Fraction(0)) / len(values)


def variance(values):
    avg = mean(values)
    return mean([(value - avg) ** 2 for value in values])


alpha = Fraction(1)
delta_value = Fraction(3)
gamma_multiplier = [Fraction(1), Fraction(1)]
skill = [Fraction(9, 10), Fraction(11, 10)]

inverse_skill = [1 / value for value in skill]
mu_skill = mean(skill)
expected_inverse_skill = mean(inverse_skill)
var_gamma_over_skill = variance(
    [gamma / current_skill for gamma, current_skill in zip(gamma_multiplier, skill)]
)

condition_30_left = Fraction(1)
condition_30_right = mu_skill * expected_inverse_skill
a0 = (
    delta_value**2
    * alpha**2
    / 2
    * (condition_30_left - condition_30_right)
)
theta_star = -a0 / (2 * var_gamma_over_skill)
slope_at_one = a0 + 2 * var_gamma_over_skill
effort_at_one = [
    alpha**2 * delta_value**2 * current_skill / 4 - 1 / current_skill
    for current_skill in skill
]

assert condition_30_left < condition_30_right
assert all(effort > 0 for effort in effort_at_one)
assert theta_star > 1
assert slope_at_one < 0

print("Counterexample to Proposition 3(b)'s claimed slope at theta=1")
print(f"condition (30): {condition_30_left} < {condition_30_right}")
print(f"Var(Gamma/s): {var_gamma_over_skill}")
print(f"a0: {a0}")
print(f"theta*: {theta_star} = {float(theta_star):.6f}")
print(f"slope at theta=1: {slope_at_one} = {float(slope_at_one):.6f}")
print("effort at theta=1:", ", ".join(str(value) for value in effort_at_one))

print("\nVariance path for the level V(theta)")
for theta in [Fraction(0), Fraction(1), theta_star, Fraction(3)]:
    values = [
        gamma
        * (alpha**2 * delta_value**2 * current_skill / 4 + theta / current_skill)
        for gamma, current_skill in zip(gamma_multiplier, skill)
    ]
    print(f"theta={float(theta):.6f}, Var[V]={float(variance(values)):.8f}")
