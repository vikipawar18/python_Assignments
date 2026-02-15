# Q10: Try to open and write to a file that is not writable:

def write_to_file(filename , data) :

    try:

        with open(filename, 'w') as f:

            f.write(data)

    except IOError as e :

        print(f"An IOError occurred: {e}")

    except Exception as e:

        print(f"An unexpected error occured: {e}")


write_to_file('/root/protected_file.txt' , 'hello World')

write_to_file('writable_file.txt' , "hello world in writable file ")