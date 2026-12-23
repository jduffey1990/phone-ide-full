def leaderboard(names, scores):
    return [
        f"{rank}. {name} ({score})"
        for rank, (name, score) in enumerate(zip(names, scores), start=1)
    ]
