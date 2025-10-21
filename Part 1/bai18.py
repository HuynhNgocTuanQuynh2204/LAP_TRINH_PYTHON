import numpy as np

# Ma trận K
K = np.array([[6, 24, 1],
              [13, 16, 10],
              [20, 17, 15]])

# Chuyển đổi mã sinh viên "22NS057" sang số (A=0, B=1,..., Z=25, 0-9 cũng gán giá trị)
# Giả sử: A=0,...,Z=25, số '0'->26, '1'->27,...,'9'->35
def char_to_num(c):
    if c.isalpha():
        return ord(c.upper()) - ord('A')
    else:
        return 26 + int(c)

msv = "22NS057"
nums = [char_to_num(c) for c in msv]

# Chia thành các khối 3
while len(nums) % 3 != 0:
    nums.append(23)  # Thêm 'X'=23 để padding

blocks = [nums[i:i+3] for i in range(0, len(nums), 3)]

# Mã hóa Hill: C = K*P mod 26
cipher_blocks = []
for block in blocks:
    P = np.array(block).reshape(3,1)
    C = np.dot(K, P) % 26
    cipher_blocks.append(C.flatten())

cipher_nums = np.concatenate(cipher_blocks).tolist()

# Chuyển lại thành chữ
def num_to_char(n):
    return chr((n % 26) + ord('A'))

cipher_text = ''.join(num_to_char(n) for n in cipher_nums)

cipher_nums, cipher_text
print("Mã số sinh viên sau khi mã hóa:", cipher_nums)
print("Văn bản mã hóa:", cipher_text)