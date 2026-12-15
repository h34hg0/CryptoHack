enc = 'label'

flag = ''
for c in enc:
    flag += chr(ord(c) ^ 13)
print(f"crypto{{{flag}}}")