def solution(A):
    cars_going_east = 0
    passing_cars = 0
    for car in A:
        if car == 0:
            cars_going_east += 1
        else:
            passing_cars += cars_going_east
            if passing_cars > 1000000000:
                return -1

    return passing_cars
