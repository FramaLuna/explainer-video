#@ loop
for epoch in range(1000):
    output = network(inputs)
    error = loss(output, target)

    error.backward()

    for weight in network.parameters():
        weight -= rate * weight.grad
#@ end
