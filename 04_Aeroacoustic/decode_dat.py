with open('./HART_Blade.dat', 'rb') as binary_file:
    raw_data = binary_file.read()
#    str_data = raw_data.decode('utf-8', 'ignore')
    print(str_data)