#Python Tkinter GUI for tic tac toe gamwe
import tkinter as tk
import tkinter.messagebox

root = tk.Tk()
root.title("TIC-TAC-TOE")
root.geometry("700x700")  # Set window size

digits=[1,2,3,4,5,6,7,8,9]
mark=("")
count=0
panels = ['panel'] + [None] * 9

def checker(digit):
    global mark,count,digits
    if digit not in digits:
        tkinter.messagebox.showinfo("Invalid Move")
        return

    # determine mark
    if count % 2 == 0:
        mark = "X"
    else:
        mark = "O"

    # place mark
    count += 1
    try:
        if panels[digit] is not None:
            panels[digit].config(text=mark)
    except Exception:
        pass

    # remove available digit
    digits.remove(digit)

    def win():
        if panels[1]['text']==panels[2]['text']==panels[3]['text']!="":
            return panels[1]['text']
        if panels[4]['text']==panels[5]['text']==panels[6]['text']!="":
            return panels[4]['text']
        if panels[7]['text']==panels[8]['text']==panels[9]['text']!="":
            return panels[7]['text']
        if panels[1]['text']==panels[4]['text']==panels[7]['text']!="":
            return panels[1]['text']
        if panels[2]['text']==panels[5]['text']==panels[8]['text']!="":
            return panels[2]['text']
        if panels[3]['text']==panels[6]['text']==panels[9]['text']!="":
            return panels[3]['text']
        if panels[1]['text']==panels[5]['text']==panels[9]['text']!="":
            return panels[1]['text']
        if panels[3]['text']==panels[5]['text']==panels[7]['text']!="":
            return panels[3]['text']
        return None

    winner = win()
    if winner:
        tkinter.messagebox.showinfo("Result", f"Player {winner} Wins!")
        root.destroy()
        return

    if count > 8:
        tkinter.messagebox.showinfo("Result", "Match Tied!!")
        root.destroy()

# Labels at top
label=tk.Label(root, text="X", font="Times 20 bold")
label.grid(row=0, column=0)
label2=tk.Label(root, text="O", font="Times 20 bold")
label2.grid(row=0, column=1)

# Create 9 buttons for positions 1-9 (bigger size)
button1 = tk.Button(root, text="", width=20, height=8, command=lambda: checker(1))
button2 = tk.Button(root, text="", width=20, height=8, command=lambda: checker(2))
button3 = tk.Button(root, text="", width=20, height=8, command=lambda: checker(3))
button4 = tk.Button(root, text="", width=20, height=8, command=lambda: checker(4))
button5 = tk.Button(root, text="", width=20, height=8, command=lambda: checker(5))
button6 = tk.Button(root, text="", width=20, height=8, command=lambda: checker(6))
button7 = tk.Button(root, text="", width=20, height=8, command=lambda: checker(7))
button8 = tk.Button(root, text="", width=20, height=8, command=lambda: checker(8))
button9 = tk.Button(root, text="", width=20, height=8, command=lambda: checker(9))

# Store in panels list
panels[1] = button1
panels[2] = button2
panels[3] = button3
panels[4] = button4
panels[5] = button5
panels[6] = button6
panels[7] = button7
panels[8] = button8
panels[9] = button9

# Display in 3x3 grid
button1.grid(row=1, column=0)
button2.grid(row=1, column=1)
button3.grid(row=1, column=2)
button4.grid(row=2, column=0)
button5.grid(row=2, column=1)
button6.grid(row=2, column=2)
button7.grid(row=3, column=0)
button8.grid(row=3, column=1)
button9.grid(row=3, column=2)

root.mainloop()