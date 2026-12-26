LINE = 'Mayo outside, cheddar+Gruyère+Dijon inside, lid on, low 3 min a side: crisp crust, molten centre, no burn.'

print(LINE)
try:
    import os
    os.makedirs('/output', exist_ok=True)
    open('/output/entry.txt','w').write(LINE+'\n')
except OSError:
    pass
