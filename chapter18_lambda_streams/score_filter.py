# --- Robo-Pal's Smart Score Filter ---

scores = [10, 55, 20, 80, 45, 95]
print("All scores:", scores)

# 1. FILTER - Pick scores > 50
# lambda s: s > 50 is a tiny function that says: "Is the score more than 50?"
high_scores = list(filter(lambda s: s > 50, scores))
print("\nHigh scores (more than 50):", high_scores)

# 2. MAP - Give everyone 5 bonus points!
# lambda s: s + 5 is a tiny function that says: "Add 5 to the score!"
bonus_scores = list(map(lambda s: s + 5, scores))
print("\nScores after bonus points:", bonus_scores)

# See how much we did with just a few lines of code? 
# Lambda and Streams make you a very powerful programmer!
