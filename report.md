---
title: "Advanced Statistics and Probability Project"
---

# Data

We used a sample of 60 students. For each student we have a quiz score out of 25 and whether they passed the lab (1 = passed, 0 = failed). The data is in `data/sample.csv`.

- Sample size: n = 60
- Sample mean: 13.74
- Sample variance: 9.84 (standard deviation 3.14)
- Students who passed: 29, so the sample proportion is 29/60 = 0.483

All work is done at 95% confidence (alpha = 0.05). The code is in `stats_project.py`.

# Part 1: Confidence Intervals

**Mean.** The population standard deviation is unknown, so we used the t distribution with n - 1 = 59 degrees of freedom:
x̄ ± t(0.025, 59) · s/√n

**Variance.** We used the chi-square distribution with 59 degrees of freedom:
( (n-1)s² / χ²(0.025) , (n-1)s² / χ²(0.975) )

**Proportion.** n is large (np and n(1-p) are both more than 10), so we used the normal approximation:
p̂ ± z(0.025) · √(p̂(1-p̂)/n)

| Parameter | Lower | Upper |
|---|---|---|
| Mean | 12.930 | 14.551 |
| Variance | 7.072 | 14.642 |
| Proportion | 0.357 | 0.610 |

![](figures/ci_mean.png){width=75%}

![](figures/ci_variance.png){width=75%}

![](figures/ci_proportion.png){width=75%}

We are 95% confident that the true mean score is between 12.93 and 14.55, the true variance is between 7.07 and 14.64, and the true pass rate is between 35.7% and 61%.

# Part 2: Tests of Hypothesis

All tests are two-tailed with alpha = 0.05. We reject H0 when the p-value is less than 0.05.

| Test | H0 | H1 | Test statistic | p-value | Decision |
|---|---|---|---|---|---|
| Mean | μ = 12 | μ ≠ 12 | t = 4.297 | 0.0001 | Reject H0 |
| Variance | σ² = 9 | σ² ≠ 9 | χ² = 64.525 | 0.579 | Fail to reject H0 |
| Proportion | p = 0.5 | p ≠ 0.5 | z = -0.258 | 0.796 | Fail to reject H0 |

In each graph the red areas are the rejection regions and the green line is our test statistic.

![](figures/test_mean.png){width=75%}

![](figures/test_variance.png){width=75%}

![](figures/test_proportion.png){width=75%}

# Conclusions

1. **Mean:** the test is significant. The average score is different from 12 (it is higher). This agrees with the confidence interval, which does not contain 12.
2. **Variance:** the test is not significant. We don't have enough evidence that the variance is different from 9. The value 9 is inside the confidence interval.
3. **Proportion:** the test is not significant. We don't have enough evidence that the pass rate is different from 50%. The value 0.5 is inside the confidence interval.

The variance interval and test assume the scores are roughly normally distributed.
