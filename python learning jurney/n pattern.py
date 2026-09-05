def pattern_n_print(height):
    for i in range(height):
        for j in range(height):
            if j == 0 or j == height - 1 or j == i:
                print('*', end='')
            else:
                print(' ', end='')  
        print()   
        
        
height = 7
pattern_n_print(height)               