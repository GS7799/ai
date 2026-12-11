#Set A ) 1

inputs = [(0,0), (0,1), (1,0), (1,1)]

and_output = [0, 0, 0, 1]
or_output  = [0, 1, 1, 1]

def train(output):
    w1 = 0
    w2 = 0
    bias = 0
    lr = 1

    for epoch in range(1, 20):
        error = 0

        for i in range(4):
            x1, x2 = inputs[i]

            y = 1 if (w1*x1 + w2*x2 + bias) > 0 else 0

            e = output[i] - y

            w1 = w1 + lr * e * x1
            w2 = w2 + lr * e * x2
            bias = bias + lr * e

            error += abs(e)

        if error == 0:
            return w1, w2, bias, epoch

print("AND Gate:", train(and_output))
print("OR Gate:", train(or_output))
