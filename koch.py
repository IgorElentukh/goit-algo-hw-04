import turtle


def koch_curve(t, length, order):
    if order == 0:
        t.forward(length)
    else:
        new_length = length / 3
        
        koch_curve(t, new_length, order - 1)  # 1-ша частина
        t.left(60)
        
        koch_curve(t, new_length, order - 1)  # 2-га частина (вгору)
        t.right(120)
        
        koch_curve(t, new_length, order - 1)  # 3-тя частина (вниз)
        t.left(60)

        koch_curve(t, new_length, order - 1)


def draw_snowflake(length, order):
    window = turtle.Screen()
    window.bgcolor("white")

    t = turtle.Turtle()
    t.speed(0)

    t.penup()
    t.goto(-length / 2, length / 3)
    t.pendown()

    for _ in range(3):
        koch_curve(t, length, order)
        t.right(120)

    window.mainloop()


if __name__ == "__main__":
    draw_snowflake(length=300, order=3)