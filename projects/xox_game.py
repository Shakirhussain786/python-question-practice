#XOX GAME

class xox_game:
    def __init__(self):

        self.main = "   |   |    \n   |   |   \n   |   |   "

        self.row_1 = False
        self.row_2 = False
        self.row_3 = False

        self.col_1 = False
        self.col_2 = False
        self.col_3 = False

        self.x_axis_1 = False
        self.x_axis_2 = False

        self.button = {
            1:False,
            2:False,
            3:False,
            4:False,
            5:False,
            6:False,
            7:False,
            8:False,
            9:False
        }


    def check_button(self,x):
        for i in self.button:
                    if x in self.button and self.button[i] == False:
                            pass
                    else:
                        print("this option is already opened")
                        continue


    def check_win_for_row_1():
        

    def check_win_for_row_2():
        pass

    def check_win_for_row_3():
        pass



    def check_winfor_col(self):
        pass

    def check_win_foe_axis(self):
        pass

    def gameplay(self):

        name_1 = input("set your 1st player name:").lower()
        name_2 = input("set your 2nd player name:").lower()

        while True:
            print("---wellcom to X-O-X game---")
            turn = 0
                      
            if turn % 2 == 0:
                user_1 = int(input("Choose position: "))
                if user_1 == 1:
                    self.check_button(user_1)

                elif user_1 == 2:
                    self.check_button(user_1)
                elif user_1 == 3:
                    self.check_button(user_1)
                elif user_1 == 4:
                    self.check_button(user_1)
                elif user_1 == 5:
                    self.check_button(user_1)
                elif user_1 == 6:
                    self.check_button(user_1)
                elif user_1 == 7:
                    self.check_button(user_1)
                elif user_1 == 8:
                    self.check_button(user_1)
                elif user_1 == 9:
                    self.check_button(user_1)
                else:
                    print("out of range select !")
                    continue

                turn += 1
            else:
                user_2 = int(input("Choose option: "))
                if user_2 == 1:
                    self.check_button(user_2)
                elif user_2 == 2:
                    self.check_bu2ton(user_2)
                elif user_2 == 3:
                    self.check_button(user_2)
                elif user_2 == 4:
                    self.check_button(user_2)
                elif user_2 =
                    self.check_button(user_2)
                elif user_2 == 6:
                    self.check_button(user_2)
                elif user_2 == 7:
                    self.check_button(user_2)
                elif user_2 == 8:
                    self.check_button(user_2)
                elif user_2 == 9:
                    self.check_button(user_2)
                else:
                    print("out of range select !")
                    continue
                
                turn += 1
