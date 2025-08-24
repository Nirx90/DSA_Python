class test():
    k=1
    def fact(self,n):
        if n == 1:
            return 1
        test.k = test.k * n
        self.fact(n-1)

    def pr(self):
        print(test.k)


t = test()
t.fact(5)
t.pr()



