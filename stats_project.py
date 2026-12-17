# Advanced Statistics and Probability Project
# Part 1: confidence intervals for the mean, variance and proportion
# Part 2: hypothesis tests for the mean, variance and proportion

import math
import numpy as np
import matplotlib.pyplot as plt
from scipy import stats

# ---------------- data ----------------
# scores: quiz scores out of 25, passed: 1 = passed the lab, 0 = failed
data = np.loadtxt("data/sample.csv", delimiter=",", skiprows=1)
scores = data[:, 0]
passed = data[:, 1]

n = len(scores)
mean = np.mean(scores)
var = np.var(scores, ddof=1)      # sample variance (divide by n-1)
sd = math.sqrt(var)
x = int(np.sum(passed))           # number who passed
p_hat = x / n

conf = 0.95
alpha = 0.05

print("n =", n)
print("mean =", round(mean, 4), " variance =", round(var, 4), " p_hat =", round(p_hat, 4))


# ---------------- Part 1: confidence intervals ----------------

# mean (sigma unknown -> t distribution with n-1 degrees of freedom)
t_crit = stats.t.ppf(1 - alpha / 2, n - 1)
mean_low = mean - t_crit * sd / math.sqrt(n)
mean_high = mean + t_crit * sd / math.sqrt(n)

# variance (chi-square with n-1 degrees of freedom)
chi_right = stats.chi2.ppf(1 - alpha / 2, n - 1)
chi_left = stats.chi2.ppf(alpha / 2, n - 1)
var_low = (n - 1) * var / chi_right
var_high = (n - 1) * var / chi_left

# proportion (normal approximation)
z_crit = stats.norm.ppf(1 - alpha / 2)
p_low = p_hat - z_crit * math.sqrt(p_hat * (1 - p_hat) / n)
p_high = p_hat + z_crit * math.sqrt(p_hat * (1 - p_hat) / n)

print("\nPart 1: 95% confidence intervals")
print("Mean:       Lower =", round(mean_low, 3), " Upper =", round(mean_high, 3))
print("Variance:   Lower =", round(var_low, 3), " Upper =", round(var_high, 3))
print("Proportion: Lower =", round(p_low, 3), " Upper =", round(p_high, 3))


def plot_interval(title, symbol, estimate, low, high, color, file):
    plt.figure(figsize=(7, 2.5))
    plt.hlines(0, low, high, color=color, linewidth=3)
    plt.vlines([low, high], -0.1, 0.1, color=color, linewidth=3)
    plt.plot(estimate, 0, "ro", markersize=9)
    plt.text(low, -0.3, "Lower = " + str(round(low, 3)), ha="center")
    plt.text(high, -0.3, "Upper = " + str(round(high, 3)), ha="center")
    plt.text(estimate, 0.2, "estimate = " + str(round(estimate, 3)), ha="center")
    plt.ylim(-0.5, 0.5)
    margin = (high - low) * 0.25
    plt.xlim(low - margin, high + margin)
    plt.yticks([])
    plt.xlabel(symbol)
    plt.title(title)
    plt.tight_layout()
    plt.savefig(file)
    plt.close()


plot_interval("95% CI for the mean", "mu", mean, mean_low, mean_high, "blue", "figures/ci_mean.png")
plot_interval("95% CI for the variance", "sigma^2", var, var_low, var_high, "green", "figures/ci_variance.png")
plot_interval("95% CI for the proportion", "p", p_hat, p_low, p_high, "purple", "figures/ci_proportion.png")


# ---------------- Part 2: hypothesis tests (two-tailed, alpha = 0.05) ----------------

mu0 = 12      # H0: mu = 12
var0 = 9      # H0: sigma^2 = 9
p0 = 0.5      # H0: p = 0.5

# mean: t test
t_stat = (mean - mu0) / (sd / math.sqrt(n))
t_p = 2 * (1 - stats.t.cdf(abs(t_stat), n - 1))

# variance: chi-square test
chi_stat = (n - 1) * var / var0
chi_p = 2 * min(stats.chi2.cdf(chi_stat, n - 1), 1 - stats.chi2.cdf(chi_stat, n - 1))

# proportion: z test
z_stat = (p_hat - p0) / math.sqrt(p0 * (1 - p0) / n)
z_p = 2 * (1 - stats.norm.cdf(abs(z_stat)))


def decision(p_value):
    if p_value < alpha:
        return "Reject H0 (significant)"
    return "Fail to reject H0 (not significant)"


print("\nPart 2: hypothesis tests, alpha = 0.05")
print("Mean:       H0: mu = 12       t =", round(t_stat, 3), " p-value =", round(t_p, 4), " ->", decision(t_p))
print("Variance:   H0: sigma^2 = 9   chi2 =", round(chi_stat, 3), " p-value =", round(chi_p, 4), " ->", decision(chi_p))
print("Proportion: H0: p = 0.5       z =", round(z_stat, 3), " p-value =", round(z_p, 4), " ->", decision(z_p))


def plot_test(title, dist, stat, left_crit, right_crit, label, file):
    xs = np.linspace(dist.ppf(0.0005), dist.ppf(0.9995), 500)
    xs = np.linspace(min(xs[0], stat - 0.5), max(xs[-1], stat + 0.5), 500)
    ys = dist.pdf(xs)
    plt.figure(figsize=(7, 3.5))
    plt.plot(xs, ys, color="black")
    plt.fill_between(xs, ys, where=(xs <= left_crit), color="red", alpha=0.4, label="rejection region")
    plt.fill_between(xs, ys, where=(xs >= right_crit), color="red", alpha=0.4)
    plt.axvline(stat, color="green", linewidth=2, label=label + " = " + str(round(stat, 3)))
    plt.title(title)
    plt.legend()
    plt.tight_layout()
    plt.savefig(file)
    plt.close()


t_dist = stats.t(n - 1)
chi_dist = stats.chi2(n - 1)
z_dist = stats.norm()

plot_test("Test for the mean: " + decision(t_p), t_dist, t_stat,
          t_dist.ppf(alpha / 2), t_dist.ppf(1 - alpha / 2), "t", "figures/test_mean.png")
plot_test("Test for the variance: " + decision(chi_p), chi_dist, chi_stat,
          chi_dist.ppf(alpha / 2), chi_dist.ppf(1 - alpha / 2), "chi2", "figures/test_variance.png")
plot_test("Test for the proportion: " + decision(z_p), z_dist, z_stat,
          z_dist.ppf(alpha / 2), z_dist.ppf(1 - alpha / 2), "z", "figures/test_proportion.png")

print("\nGraphs saved in the figures folder.")
