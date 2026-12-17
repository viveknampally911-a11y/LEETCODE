class MyStack(object):

    def __init__(self):
        self.st=[]
        

    def push(self, x):
        self.st.append(x)
        for i in range(len(self.st)-1):
            self.st.append(self.st.pop(0))

    def pop(self):
        return self.st.pop(0)
        

    def top(self):
        return self.st[0]
        

    def empty(self):
        return len(self.st)==0
        


# Your MyStack object will be instantiated and called as such:
# obj = MyStack()
# obj.push(x)
# param_2 = obj.pop()
# param_3 = obj.top()
# param_4 = obj.empty()