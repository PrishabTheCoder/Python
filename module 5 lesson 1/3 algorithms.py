






def sum_formula(n):
    """Plan:: Use the formula n * (n + 1)// 2. No loop/"""  
    total = n * (n +1)//2
    steps=1
    return total,steps


def sum_loop(n):
    """plan: add each students points one student at a time"""
    total = 0
    steps = 0
    for student in range(1, n + 1):
        total = total + student
        steps = steps +1
    return total, steps


def sum_double_loop(n):
    """plan count every single point, one point at a time (a loop inside a loop)"""
    total = 0
    steps =0
    for student in range(1, n + 1):
        for point in range(1, student + 1):
            total = total +1
            steps = steps+1
    return total,steps


n = int(input("how many students in the contest"))
print("contest wiith n=", n, "students (students k earns k points)")
print()
total, steps = sum_formula(n)
print("formula   : total =", total,"    steps =",steps)
total, steps = sum_loop(n)
print("Loop    : total =", total, "   steps =", steps)
total, steps = sum_double_loop(n)
print("Double Loop : total =", total, "  steps =", steps)
print()
print("samee total, different number of steps.")
