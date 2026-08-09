# Monte Carlo法を用いて円周率（Pi）を数値的に近似計算するプログラム。
# 単位円内にランダムな点を生成する割合から円周率を算出する。
# 推定値、実際値との誤差、実行時間を計測して出力する。

import random
import time

def estimate_pi(num_samples: int = 1_000_000) -> float:
    inside_circle = 0
    for _ in range(num_samples):
        x = random.random()
        y = random.random()
        if x**2 + y**2 <= 1.0:
            inside_circle += 1
    return 4 * inside_circle / num_samples

if __name__ == "__main__":
    samples = 10_000_000
    print(f"Estimating Pi using Monte Carlo method with {samples:,} samples...")
    start_time = time.time()
    pi_estimate = estimate_pi(samples)
    elapsed = time.time() - start_time
    print(f"Estimated Pi: {pi_estimate}")
    print(f"Actual Pi:    3.141592653589793")
    print(f"Error:        {abs(pi_estimate - 3.141592653589793):.6f}")
    print(f"Time taken:   {elapsed:.4f} seconds")
