# Local vs. Global

# Predict the output BEFORE running the code.
# Then run it and explain the result in comments.

score = 50

def update_score():
    score = 100
    return score

print(update_score()) # 100
print(score) # 50


# Write a second function that reads the global score
# and returns score + 10 without changing score.
def global_score():
    return score + 10

print(score) # 50
print(global_score()) # 60
print(score)