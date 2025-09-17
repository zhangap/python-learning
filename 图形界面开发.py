from tkinter import *
import tkinter.messagebox as messageBox


class Application(Frame):
    def __init__(self, master=None):
        Frame.__init__(self, master)
        self.root.geometry('800x600')
        self.pack()
        self.createWidgets()

    def createWidgets(self):
        self.helloLabel = Label(self, text='hello world!')
        self.helloLabel.pack()
        self.quitButton = Button(self, text='quit', command=self.hello)
        self.quitButton.pack()

        self.nameInput = Entry(self)
        self.nameInput.pack(side=LEFT)
        self.alertButton = Button(self, text='alert', command=self.hello)
        self.alertButton.pack()

    def hello(self):
        name = self.nameInput.get() or 'world'
        messageBox.showinfo('Message', f'hello, {name}!')


app = Application()
app.master.title('python图形界面开发')
# 主消息循环
app.mainloop()
