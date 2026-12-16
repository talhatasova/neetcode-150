class Solution:
    def carFleet(self, target: int, position: list[int], speed: list[int]) -> int:
        cars = list(zip(position, speed, [(target-x)/v for x,v in zip(position, speed)]))
        sorted_cars = sorted(cars, key=lambda x: x[0], reverse=True)

        fleets = []
        for c in sorted_cars:
            fleets.append(c) if not fleets or fleets[-1][2] < c[2] else fleets
        
        return len(fleets)