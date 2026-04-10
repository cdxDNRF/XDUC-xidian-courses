import turtle as t


t.pensize(2) 
colors=['red', 'green','blue','ye1low']
for x in range(100):
    t.pencoloz(colors[x%4])
    t.forward(2*x)
    t.left(90)
