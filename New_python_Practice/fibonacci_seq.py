# generate fibonacci series 
def get_fibo(num):
    fibo_seq=[0,1]
    while len(fibo_seq)<num:
        next_term = fibo_seq[-1] + fibo_seq[-2]
        fibo_seq.append(next_term)
    return fibo_seq

num = int(input("enter a number :"))
print(get_fibo(num))
