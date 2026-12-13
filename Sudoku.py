#reads 9 rows of the Sudoku, each containing 9 digits 
#(check carefully if the data entered are valid)
#outputs Yes if the Sudoku is valid, and No otherwise.
# A function that checks whether a list passed as an argument contains
# nine digits from '1' to '9'.
def checkset(digs):
    return sorted(list(digs)) == [chr(x + ord('0')) for x in range(1, 10)]

# A list of rows representing the sudoku.
rows = [ ]
for r in range(9):
    rows.append(input())

ok = True

# Check if all rows are good.
for r in range(9):
    if not checkset(rows[r]):
        ok = False
        break


# Check if all columns are good.
if ok:
    for c in range(9):
        col=[]
        for r in range(9):
            col.append(rows[r][c])
        if not checkset(col):
            ok = False
            break


# Check if all sub-squares (3x3) are good.
if ok:
    for r in range(0, 9, 3):
        for c in range(0, 9, 3):
            sqr = rows[r][c:c+3] + rows[r+1][c+3] + rows[r+2][c+3]
            if not checkset(sqr):
                ok = False
                break

if ok:
    print("Yes")
else:
    print("No")
    
