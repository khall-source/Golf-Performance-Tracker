import time
import runpy
from unittest.mock import patch

times = []

for i in range(25):
    with patch("builtins.input", side_effect=["2", "3"]):
        start = time.perf_counter()
        runpy.run_module("GolfTrackerUI.main", run_name="__main__")
        end = time.perf_counter()

    times.append(end - start)

passed = sum(1 for t in times if t <= 3)

print("\nNFR-1 Performance Test Results")
print("--------------------------------")
print("Total requests: 25")
print("Required threshold: 3 seconds")
print(f"Average time: {sum(times) / 25:.6f} seconds")
print(f"Maximum time: {max(times):.6f} seconds")
print(f"Requests within threshold: {passed}/25")

if passed == 25:
    print("Result: PASS")
else:
    print("Result: FAIL")