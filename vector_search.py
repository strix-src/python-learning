from cosine_sim import cosine

data = [
        ('I am your father', [0.9,0.1,0.3]),
        ('I love you', [0.1,0.9,0.01]),
        ('I love you too', [0.1,0.9,0.02]),
        ]
query = [0.1, 0.9, 0.0]
result = []
for text, vec in data:
    result.append((text, cosine(query, vec)))
ranked = sorted(result, key=lambda x: x[1], reverse=True)
print(ranked[:2])
    
