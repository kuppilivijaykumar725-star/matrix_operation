def add_mat():
    m = [None,None]
    z = []
    w = []
    for v in range(2):
        a = int(input('Enter No Of Colums:'))
        n = int(input('Enter No Of Rows:'))
        m[v] = []
        for i in range(n):
            num = list(map(int, input().split()))[:a]
            m[v].append(num)
        print(m[v])
    for j in range(n):
        for k in range(a):
            c = (m[0][j][k])+(m[1][j][k])
            z.append(c)
    for s in range(0,a*n,n):
        w.append(z[s:s+a])
    print('Add Of Matrix:',w) 
def sub_mat():
    m = [None,None]
    z = []
    w = []
    for v in range(2):
        a = int(input('Enter No Of Colums:'))
        n = int(input('Enter No Of Rows:'))
        m[v] = []
        for i in range(n):
            num = list(map(int, input().split()))[:a]
            m[v].append(num)
        print(m[v])
    for j in range(n):
        for k in range(a):
            c = (m[0][j][k])-(m[1][j][k])
            z.append(c)
    for s in range(0,a*n,n):
        w.append(z[s:s+a])
    print('sub Of Matrix:',w)         
def mult_mat():
    m = [None, None]
    r = []
    c = []
    a = []
    w = []

    # Input matrices
    for v in range(2):

        a.append(int(input('Enter No Of Columns: ')))
        n = int(input('Enter No Of Rows: '))

        if v == 0:
            n1 = n
        else:
            n2 = n

        m[v] = []

        for i in range(n):
            num = list(map(int, input().split()))[:a[v]]
            m[v].append(num)

        print(m[v])

    if a[0] != n2:
        print("Matrix multiplication is not possible")
        print("Columns of first matrix must equal rows of second matrix")

    else:

        # First matrix rows
        for i in range(n1):
            r.append([])

            for k in range(a[0]):
                r[i].append(m[0][i][k])

        # Second matrix columns
        for j in range(a[1]):
            c.append([])

            for k in range(n2):
                c[j].append(m[1][k][j])

        # Result storage
        for i in range(n1 * a[1]):
            w.append(None)

        # Multiplication
        for i in range(n1):
            for j in range(a[1]):

                w[i * a[1] + j] = []

                for k in range(a[0]):
                    w[i * a[1] + j].append(
                        r[i][k] * c[j][k]
                    )

        # Print result
        for i in range(n1 * a[1]):
            print(sum(w[i]))

q = int(input('Select Matrix Operation:\n1. Add Matrix\n2. Subtract Matrix\n3. Multiply Matrix\n'))
match q:
    case 1:
        add_mat()
    case 2:
        sub_mat()
    case 3: 
        mult_mat()  