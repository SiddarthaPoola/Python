course = ['Maths','Data Science','Economics','Social Sciences']
size = [78,90,56,90]
batch = ('A','B','C','D')
for i in course:#Outer loop
    for k in size:#inner loop
        b_loc = size.index(k)
        b = batch[b_loc]
        print(f"Batch{b} of size {k} shall attend {i}")