def fen_function(x):
    if x<0:
        return 0
    elif 0<= x < 5:
        return x
    elif 5<= x < 10:
        return 3*x-5
    elif 10<= x < 20:
        return 0.5*x-2
    elif x >= 20:
        return 0

while True:
    x= int(input())
    y=fen_function(x)

    print(f'x={x},y={y}')