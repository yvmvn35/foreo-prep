import numpy as np

clicks_a = 2000
sales_a = 40
clicks_b = 3000
sales_b = 58

cvr_a = sales_a / clicks_a
cvr_b = sales_b / clicks_b
real_difference = abs(cvr_a - cvr_b)

# Imagine both ads are equally good
shared_cvr = (sales_a + sales_b) / (clicks_a + clicks_b)

# Replay the ads 10,000 times
random_generator = np.random.default_rng(42)
fake_cvr_a = random_generator.binomial(clicks_a, shared_cvr, 10000) / clicks_a
fake_cvr_b = random_generator.binomial(clicks_b, shared_cvr, 10000) / clicks_b
fake_differences = abs(fake_cvr_a - fake_cvr_b)

p_value = (fake_differences >= real_difference).mean()

print("CVR A:", round(cvr_a * 100, 2), "%")
print("CVR B:", round(cvr_b * 100, 2), "%")
print("If the ads were equal, luck would give this gap:", round(p_value * 100, 1), "% of the time")

if p_value < 0.05:
    print("The difference looks real.")
else:
    print("Not enough data. Keep testing.")