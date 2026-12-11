#2)

x = [(-1,-1), (-1,1), (1,-1), (1,1)]
t = [-1, -1, -1, 1]

w1 = 0
w2 = 0
b = 0

for epoch in range(10):
    error = 0

    for i in range(4):
        net = w1*x[i][0] + w2*x[i][1] + b

        y = 1 if net >= 0 else -1

        if y != t[i]:
            w1 = w1 + t[i]*x[i][0]
            w2 = w2 + t[i]*x[i][1]
            b = b + t[i]
            error += 1

    print("Epoch", epoch+1, "Weights:", w1, w2, "Bias:", b)

    if error == 0:
        break

print("Final Weights:", w1, w2)
print("Final Bias:", b)
