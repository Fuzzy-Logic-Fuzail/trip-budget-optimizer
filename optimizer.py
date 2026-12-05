def optimize_trip(budget, activities):
  n = len(activities)
  dp = [[0] * (budget + 1) for _ in range(n + 1)]

  for i in range(1, n + 1):
    cost = activities[i - 1]["cost"]
    score = activities[i - 1]["score"]

    for b in range(budget + 1):
      if cost <= b:
        dp[i][b] = max(dp[i - 1][b], score + dp[i - 1][b - cost])
      else:
        dp[i][b] = dp[i - 1][b]

  chosen_activities = []
  b = budget
  for i in range(n, 0, -1):
    if dp[i][b] != dp[i - 1][b]:
      activity = activities[i - 1]
      chosen_activities.append(activity)
      b -= activity["cost"] 
  chosen_activities.reverse()  
  total_score = dp[n][budget]
  total_cost = sum(item["cost"] for item in chosen_activities)

  return chosen_activities, total_score, total_cost




activities = [
    {"name": "Beach day", "cost": 500, "score": 8},
    {"name": "Scuba diving", "cost": 2500, "score": 10},
    {"name": "Street food tour", "cost": 400, "score": 7},
    {"name": "Museum pass", "cost": 300, "score": 5},
    {"name": "Sunset boat cruise", "cost": 1200, "score": 9},
    {"name": "City walking tour", "cost": 150, "score": 6},
]

budget=2000
print(optimize_trip(budget, activities))