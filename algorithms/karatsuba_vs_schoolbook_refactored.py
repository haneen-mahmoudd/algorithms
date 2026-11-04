import random
from timeit import timeit

def standard_multiplication(a, b):
    return a * b

def recursive_karatsuba(a, b):
    if a < 0 or b < 0:
        factor = -1 if (a < 0) != (b < 0) else 1
        return factor * recursive_karatsuba(abs(a), abs(b))
    if a < 10 or b < 10:
        return a * b
        
    num_digits = max(len(str(a)), len(str(b)))
    split_pos = num_digits // 2
    multiplier = 10**split_pos
    
    high_a, low_a = divmod(a, multiplier)
    high_b, low_b = divmod(b, multiplier)
    
    part0 = recursive_karatsuba(low_a, low_b)
    part2 = recursive_karatsuba(high_a, high_b)
    part1 = recursive_karatsuba(low_a + high_a, low_b + high_b) - part0 - part2
    
    return part2 * multiplier * multiplier + part1 * multiplier + part0

if __name__ == "__main__":
    for digit_count in (10, 50, 100, 300, 500):
        low_bound = 10**(digit_count - 1)
        high_bound = 10**digit_count - 1
        val_x = random.randint(low_bound, high_bound)
        val_y = random.randint(low_bound, high_bound)
        
        print(f"\nDigits: {digit_count}")
        for label_name, func_ref in (("Schoolbook", standard_multiplication), ("Karatsuba", recursive_karatsuba)):
            time_spent = timeit(lambda: func_ref(val_x, val_y), number=3)
            print(f"{label_name:10}: {time_spent:.6f}s")
            
        assert standard_multiplication(val_x, val_y) == recursive_karatsuba(val_x, val_y)
