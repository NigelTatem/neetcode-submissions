class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        n = len(position)
        position_speed_pairs = sorted(((position[i], speed[i]) for i in range(n)), reverse=True)
        slowest = 0
        fleets = 0

        for position_i, speed_i in position_speed_pairs:
            time = (target - position_i) / speed_i

            if time > slowest:
                slowest = time
                fleets += 1
        
        return fleets