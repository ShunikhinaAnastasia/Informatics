class Matrix:
    def __init__(self, data=None, rows=0, cols=0):
        if data is not None:
            self.data = data
            self.rows = len(data)
            self.cols = len(data[0])
        else:
            self.rows = rows
            self.cols = cols
            self.data = []
            for i in range(rows):
                r = []
                for j in range(cols):
                    r.append(0)
                self.data.append(r)
 
    def print_m(self):
        for r in self.data:
            print(r)
 
    def at(self, i, j):
        return self.data[i][j]
 
    def add(self, m2):
        ans = Matrix(rows=self.rows, cols=self.cols)
        for i in range(self.rows):
            for j in range(self.cols):
                ans.data[i][j] = self.data[i][j] + m2.data[i][j]
        return ans
 
    def mul_num(self, x):
        ans = Matrix(rows=self.rows, cols=self.cols)
        for i in range(self.rows):
            for j in range(self.cols):
                ans.data[i][j] = self.data[i][j] * x
        return ans
 
    def mul_mat(self, m2):
        ans = Matrix(rows=self.rows, cols=m2.cols)
        for i in range(self.rows):
            for j in range(m2.cols):
                s = 0
                for k in range(self.cols):
                    s = s + self.data[i][k] * m2.data[k][j]
                ans.data[i][j] = s
        return ans
 
    def det(self):
        if self.rows == 1:
            return self.data[0][0]
        if self.rows == 2:
            return self.data[0][0] * self.data[1][1] - self.data[0][1] * self.data[1][0]
 
        res = 0
        for c in range(self.cols):
            sub = []
            for r in range(1, self.rows):
                row_part = self.data[r][:c] + self.data[r][c+1:]
                sub.append(row_part)
            m_sub = Matrix(sub)
            sign = 1 if c % 2 == 0 else -1
            res = res + sign * self.data[0][c] * m_sub.det()
        return res
 
 
m1 = Matrix([[1, 2], [3, 4]])
m2 = Matrix([[5, 6], [7, 8]])
m0 = Matrix(rows=2, cols=2)
 
m1.print_m()
print(m1.at(0, 1))
m1.add(m2).print_m()
m1.mul_num(3).print_m()
m1.mul_mat(m2).print_m()
print(m1.det())