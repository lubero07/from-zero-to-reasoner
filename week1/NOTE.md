# REINFORCE: Vanilla vs Baseline

The learned baseline improved learning speed in some experiments, particularly for seeds 0 and 1, but this improvement was not consistent across all seeds. For seed 2, vanilla REINFORCE reached an average episode length of 500 earlier than the baseline version.

The baseline also did not reduce disagreement between seeds in our experiments. The range of final 50-episode averages was 88.8 for vanilla REINFORCE and 117.3 for the baseline version.

Mathematically, subtracting a state-dependent baseline does not change the expected policy gradient because the expected value of the baseline multiplied by the score function is zero. However, it can reduce the variance of gradient estimates. The value function estimates the expected return, allowing the algorithm to update the policy based on how much better or worse the actual return was compared to expectations.

In practice, the effectiveness of this approach depends on how accurately the value network learns. Therefore, although a baseline theoretically helps reduce variance, it does not guarantee faster learning or better final performance in every run.
