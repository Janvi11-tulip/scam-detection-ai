import matplotlib.pyplot as plt
import os

normal_count = 0
possible_count = 0
high_count = 0


def update_counts(result):

    global normal_count
    global possible_count
    global high_count

    if result == "Normal Message":
        normal_count += 1

    elif result == "⚠ Possible Scam":
        possible_count += 1

    elif result == "⚠ High Risk Scam":
        high_count += 1


def generate_graph():

    labels = ["Normal","Possible Scam","High Risk"]
    values = [normal_count,possible_count,high_count]

    plt.figure()

    plt.bar(labels,values,color=["green","orange","red"])

    plt.title("Scam Detection Analytics")

    plt.xlabel("Message Type")
    plt.ylabel("Count")

    os.makedirs("static",exist_ok=True)

    plt.savefig("static/graph.png")

    plt.close()