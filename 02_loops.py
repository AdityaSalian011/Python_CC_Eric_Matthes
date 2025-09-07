import this

## 4-3. Counting to Twenty
for val in range(1,21):
    print(val)

##  4-4. One Million
one_to_mil = [val for val in range(1, 1_00_001)]
for num in one_to_mil:
    print(num)

## 4-5. Summing a Million
print(min(one_to_mil))
print(max(one_to_mil))
import time as t 
t1 = t.time()
print(sum(one_to_mil))
t2 = t.time()
print(f'Total time taken is: {(t2-t1)* 1000:.3f}ms')

## 4-6. Odd numbers
for val in range(1,21,2):
    print(val)

mult_of_3 = list(range(3,31,3))
for num in mult_of_3:
    print(num)

##  4-8. Cubes:
cub_till_10 = [val**3 for val in range(1,11)]
for num in cub_till_10:
    print(num)

##  4-9. Cube Comprehension:
print('DONE!')