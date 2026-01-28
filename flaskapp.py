from flask import Flask, request, jsonify
import time
import base64
import io
import random
import matplotlib.pyplot as plt

app = Flask(__name__)

# Following are all the algorithms got with the help of AI #

def bubble_sort(arr):
    n = len(arr)
    for i in range(n):
        for j in range(0, n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]

def linear_search(arr, target):
    for x in arr:
        if x == target:
            return True
    return False

def binary_search(arr, target):
    left, right = 0, len(arr) - 1
    while left <= right:
        mid = (left + right) // 2
        if arr[mid] == target:
            return True
        elif arr[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    return False

def nested_loop(n):
    count = 0
    for i in range(n):
        for j in range(n):
            count += 1
    return count

def exponential(n):
    if n <= 1:
        return 1
    return exponential(n - 1) + exponential(n - 2)

# ---------------- Analysis ---------------- #

def run_analysis(algo, n, steps):
    sizes = [int(n * (i + 1) / steps) for i in range(steps)]
    times = []

    for size in sizes:
        data = list(range(size))
        random.shuffle(data)

        start = time.perf_counter()

        if algo == "bubble":
            bubble_sort(data)
        elif algo == "linear":
            linear_search(data, -1)
        elif algo == "binary":
            binary_search(sorted(data), -1)
        elif algo == "nested":
            nested_loop(size)
        elif algo == "exponential":
            exponential(min(size, 25))  # safety cap
        else:
            raise ValueError("Unsupported algorithm")

        end = time.perf_counter()
        times.append(end - start)

    return sizes, times

# ---------------- Plot ---------------- #

def generate_plot(sizes, times, algo):
    plt.figure()
    plt.plot(sizes, times, marker="o")
    plt.xlabel("n (elements)")
    plt.ylabel("Time (seconds)")
    plt.title(f"Time Complexity Analysis: {algo}")
    plt.grid(True)

    buffer = io.BytesIO()
    plt.savefig(buffer, format="png")
    plt.close()

    buffer.seek(0)
    img_base64 = base64.b64encode(buffer.read()).decode("utf-8")
    return img_base64

# ---------------- Endpoint ---------------- #

@app.route("/analyze", methods=["GET"])
def analyze():
    algo = request.args.get("algo", "").lower()
    n = int(request.args.get("n", 1000))
    steps = int(request.args.get("steps", 10))

    start_total = time.perf_counter()

    sizes, times = run_analysis(algo, n, steps)
    graph_base64 = generate_plot(sizes, times, algo)

    total_time = time.perf_counter() - start_total

    response = {
        "algorithm": algo,
        "n": n,
        "steps": steps,
        "sizes": sizes,
        "execution_times": times,
        "total_time": total_time,
        "graph_base64": graph_base64
    }

    return jsonify(response)

# ---------------- Run ---------------- #

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=3000, debug=True)
