raw=input('Enter number:')
num=int (raw) if raw.lstrip('-').isdigit() else sum(ord(e) for e in raw)
print (num)