from tkinter import *

with open("kurs.txt", "w", encoding="utf-8") as f:
    f.write("1 24.5\n")
    f.write("2 25.1\n")
    f.write("3 24.8\n")
    f.write("4 25.6\n")
    f.write("5 26.2\n")
    f.write("6 26.0\n")
    f.write("7 25.7\n")
    f.write("8 26.5\n")
    f.write("9 27.1\n")
    f.write("10 26.8\n")

dates = []
values = []

with open("kurs.txt", "r", encoding="utf-8") as f:
    for line in f:
        d, v = line.split()
        dates.append(d)
        values.append(float(v))

days = len(dates)

root = Tk()
root.title("Курс немецкой марки (Вариант 20)")
root.geometry("900x600")
root.configure(bg="#f0f0f0")

cv = Canvas(root, width=850, height=500, bg="white")
cv.pack(pady=20)

def draw_3d_chart(canvas, dates, days, values, fill_code):
    max_val = max(values)
    min_val = min(values)
    
    w = int(canvas['width'])
    h = int(canvas['height'])
    
    margin_x = 80
    margin_y = 80
    
    plot_h = h - 2 * margin_y
    plot_w = w - 2 * margin_x
    
    bar_w = plot_w / days * 0.6
    gap = plot_w / days * 0.4
    offset = 15
    
    canvas.create_text(w/2, 30, text="Курс немецкой марки к рублю", font=("Arial", 16, "bold"))
    
    canvas.create_line(margin_x, h - margin_y, w - margin_x, h - margin_y, width=2)
    canvas.create_line(margin_x, h - margin_y, margin_x, margin_y, width=2)
    
    for i in range(days):
        val = values[i]
        
        h_bar = (val / max_val) * plot_h
        
        x0 = margin_x + i * (bar_w + gap) + gap/2
        y0 = h - margin_y
        x1 = x0 + bar_w
        y1 = y0 - h_bar
        
        canvas.create_rectangle(x0, y0, x1, y1, fill=fill_code, outline="black")
        
        top_pts = [
            x0, y1, 
            x0 + offset, y1 - offset, 
            x1 + offset, y1 - offset, 
            x1, y1
        ]
        canvas.create_polygon(top_pts, fill="lightgray", outline="black")
        
        side_pts = [
            x1, y0, 
            x1 + offset, y0 - offset, 
            x1 + offset, y1 - offset, 
            x1, y1
        ]
        canvas.create_polygon(side_pts, fill="gray", outline="black")
        
        canvas.create_text(x0 + bar_w/2, y0 + 20, text=dates[i], font=("Arial", 10))
        canvas.create_text(x0 + bar_w/2, y1 - 15, text=str(val), font=("Arial", 9, "bold"))

draw_3d_chart(cv, dates, days, values, "#4CAF50")

root.mainloop()
