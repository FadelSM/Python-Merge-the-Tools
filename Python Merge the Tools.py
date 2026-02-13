def merge_the_tools(string, k):
    # Iterate through the string in chunks of size k
    for i in range(0, len(string), k):
        # Slice the substring t_i
        substring = string[i : i + k]
        
        # We use a dictionary to remove duplicates while maintaining order.
        # Starting from Python 3.7+, dictionaries maintain insertion order.
        unique_chars = dict.fromkeys(substring)
        
        # Join the keys back into a string and print
        print("".join(unique_chars.keys()))

if __name__ == '__main__':
    string, k = input(), int(input())
    merge_the_tools(string, k)
