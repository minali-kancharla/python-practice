nums = [6, 5, 2, 4, 1, 3, 6, 6, 1, 4]

asc = sorted(nums)
desc = sorted(nums, reverse=True)

letter = ["d", "a", "c", "b"]

alpha = sorted(letter)

vocab = {
    "serendipity": "Stumbling onto something good by luck.",
    "capricious": "Erratic; driven by sudden whims or unpredictable shifts.",
    "acumen": "Quickness and keenness of judgment or insight.",
    "brouhaha": "An uproar, fuss, or over-excited commotion.",
    "ephemeral": "Short-lived; fading quickly.",
    "laconic": "Saying a lot with very few words.",
}

for word, definition in vocab.items():
    sorted(word)
print(vocab)