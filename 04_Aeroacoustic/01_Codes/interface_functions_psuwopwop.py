#import binascii
def utf8len(s):
    return len(s.encode('utf-8'))
def write_patch_file(header, zones):
    
    magic_num = 42
    magic_num = magic_num.to_bytes(4, byteorder='little')

    with open('./geom.dat', 'wb') as write_file_byte:
        write_file_byte.write(magic_num)
        for key in header:
            key_value = header[key]
            if "bytes" in key:
                key_value = key_value.to_bytes(4, byteorder='little')
                write_file_byte.write(key_value)
            else:
                num_bytes = key.split('_')
                diff = int(num_bytes[1]) - utf8len(key_value)
                if diff < 0:
                    key_value = key_value[0:-diff]
                    write_file_byte.write(key_value.encode('utf-8'))
                    print(f"{key} has more than the {num_bytes[1]} bytes allowed")
                    continue
                key_value += diff*' '
                write_file_byte.write(key_value.encode('utf-8'))
        write_file_byte.close()
                    

        
    # pass

def write_header():
    pass

if __name__ == '__main__':
    header = {"version_first_bytes" : 1,
              "version_second_bytes" : 0,
              "units_32": "Pa dasdsaddddddddddasdsaewqweqsdasdqwdwqesadsssssqwqew",
              "comment_1024" : "\nTest header's comment\n if works uhull!\n lets"}
    zones = {}
    print(utf8len(header["comment_1024"]))
    write_patch_file(header, zones)