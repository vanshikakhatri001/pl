def generate_key_square(key):
    key=key.upper().replace("J","I")
    matrix=[]
    used = set()

    for char in key:
        if char.isalpha() and char not in used:
            used.add(char)
            matrix.append(char)
    for char in "ABCDEFGHIKLMNOPQRSTUVWXYZ":
        if char not in used:
            used.add(char)
            matrix.append(char)
    return[matrix[i:i+5] for i in range (0,25,5)]
#pair plaintext letters
def process_pt(plaintext):
    plaintext=plaintext.upper().replace("J","I").replace(" ","")
    plaintext_pairs=[]
    i=0
    while i < len(plaintext):
        #last alone, add X
        if i+1 == len(plaintext):
            plaintext_pairs.append(plaintext[i] + 'X')
        #duplicates
        elif plaintext[i] == plaintext[i+1]:
            plaintext_pairs.append(plaintext[i]+'X')
            i+=1
        else:
            plaintext_pairs.append(plaintext[i] + plaintext[i+1])
            i+=2
    return plaintext_pairs

def find_position(matrix,char):
    for i in range(5):
        for j in range(5):
            if matrix[i][j]==char:
                return i, j
    return None

def encrypt_pair(matrix, a, b):
    r1,c1 = find_position(matrix,a)
    r2,c2 = find_position(matrix,b)

    if r1 == r2:
        return matrix[r1][(c1+1)% 5]+ matrix[r2][(c2 +1)%5]
    elif c1 == c2:
        return matrix[c1][(r1+1)%5]+matrix[c2][(r2+1)%5]
    else:
        return matrix[r1][c2] + matrix [r2][c1]

def decrypt_pair(matrix, a, b):
    r1,c1 = find_position(matrix,a)
    r2,c2 = find_position(matrix,b)

    if r1 == r2:
        return matrix[r1][(c1-1)% 5]+ matrix[r2][(c2 -1)%5]
    elif c1 == c2:
        return matrix[c1][(r1-1)%5] + matrix[c2][(r2-1)%5]
    else:
        return matrix[r1][c2] + matrix [r2][c1]

def encrypt_text(matrix,text):
    pairs = process_pt(text)
    encrypted=""
    for pair in pairs:
        encrypted += encrypt_pair(matrix,pair[0],pair[1])
    return encrypted
def decrypt_text(matrix,text):
    decrypted=""
    for i in range(0,len(text),2):
        decrypted += decrypt_pair(matrix,text[i],text[i+1])
    return decrypted
       
#main program
key=input("Enter the key:")
plaintext=input("Enter the paintext:")

matrix=generate_key_square(key)
print("\n key matrix:")
for row in matrix:
    print(row)

encrypted=encrypt_text(matrix,plaintext)
print("ENcrypted text:",encrypted)
decrypted=decrypt_text(matrix,encrypted)
print("decrypted text:",decrypted)

