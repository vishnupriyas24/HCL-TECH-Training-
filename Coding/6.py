text = ""
undo = []
redo = []
text = "Hello"
undo.append(text)
text = "Hello World"
undo.append(text)
redo.append(undo.pop())
text = undo[-1] if undo else ""
print("Undo:", text)
undo.append(redo.pop())
text = undo[-1]
print("Redo:", text)