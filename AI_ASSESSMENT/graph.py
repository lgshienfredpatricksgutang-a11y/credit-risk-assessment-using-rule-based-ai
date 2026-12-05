import matplotlib.pyplot as plt

approaches = ["Forward Chaining", "Backward Chaining"]
accuracy = [76.03, 76.37]

plt.bar(approaches, accuracy)

plt.title("Comparison of Rule-Based AI Approaches")
plt.ylabel("Accuracy (%)")

for i, v in enumerate(accuracy):
    plt.text(i, v + 0.1, str(v))

plt.savefig("accuracy_comparison.png")
plt.show()