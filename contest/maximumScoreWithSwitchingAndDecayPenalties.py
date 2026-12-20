class Solution:
    def maxScore(self, events: list[list[int]], transitionCost: list[list[int]], decay: list[int]) -> int:
        n = len(events)

        dp = [
            {1: events[0][i]} for i in range(3)
        ]

        for i in range(1, n):
            next_dp = [{} for _ in range(3)]
            for prev in range(3):
                for k, score in dp[prev].items():
                    for curr in range(3):
                        if prev == curr:
                            cost = decay[curr] * k
                            new_k = k+1
                        else:
                            cost = transitionCost[prev][curr]
                            new_k = 1

                        new_score = score + events[i][curr] - cost
                        next_dp[curr][new_k] = max(next_dp[curr].get(new_k, float("-inf")), new_score)

            dp = next_dp

        return max(score for category in dp for score in category.values())

        
        # @cache
        # def dp(i, prev, k):
        #     if i == n:
        #         return 0

        #     state_0 = dp(i+1, 0, (k+1 if prev==0 else 1)) + events[i][0] - (transitionCost[prev][0] if prev != 0 else decay[0]*k)
        #     state_1 = dp(i+1, 1, (k+1 if prev==1 else 1)) + events[i][1] - (transitionCost[prev][1] if prev != 1 else decay[1]*k)
        #     state_2 = dp(i+1, 2, (k+1 if prev==2 else 1)) + events[i][2] - (transitionCost[prev][2] if prev != 2 else decay[2]*k)

        #     return max(state_0, state_1, state_2)

        # return max(dp(1, 0, 1)+events[0][0], dp(1, 1, 1)+events[0][1], dp(1, 2, 1)+events[0][2])
