from asyncio.windows_events import NULL
import os


class Player:

    def __init__(self, name, symbol):
        self.name = name
        self.symbol = symbol



class Game:
     
    def __init__(self,P1,P2):
        self.x =[
                     [' ','|',' ','|',' '],
                     ['-','-','-','-','-'],
                     [' ','|',' ','|',' '],
                     ['-','-','-','-','-'],
                     [' ','|',' ','|',' ']
                    ]

        self.Players = [P1,P2]
        self.CurrentPlayerIndex = 0
        self.MoveCount = 0

    def GameBoard(self):
        for row in self.x:
            print(''.join(row))

    def Moves(self,inp,s):

        if inp == 1:
            if self.x[0][0] == " ":
                self.x[0][0] = s
                self.MoveCount += 1
                return True
            else:
                print("Occupied spot")
                return False

        elif inp == 2:
            if self.x[0][2] == " ":
                self.x[0][2] = s
                self.MoveCount += 1
                return True
            else:
                print("Occupied spot")
                return False

        elif inp == 3:
            if self.x[0][4] == " ":
                self.x[0][4] = s
                self.MoveCount += 1
                return True
            else:
                print("Occupied spot")
                return False

        elif inp == 4:
            if self.x[2][0] == " ":
                self.x[2][0] = s
                self.MoveCount += 1
                return True
            else:
                print("Occupied spot")
                return False

        elif inp == 5:
            if self.x[2][2] == " ":
                self.x[2][2] = s
                self.MoveCount += 1
                return True
            else:
                print("Occupied spot")
                return False

        elif inp == 6:
            if self.x[2][4] == " ":
                self.x[2][4] = s
                self.MoveCount += 1
                return True
            else:
                print("Occupied spot")
                return False

        elif inp == 7:
            if self.x[4][0] == " ":
                self.x[4][0] = s
                self.MoveCount += 1
                return True
            else:
                print("Occupied spot")
                return False

        elif inp == 8:
            if self.x[4][2] == " ":
                self.x[4][2] = s
                self.MoveCount += 1
                return True
            else:
                print("Occupied spot")
                return False

        elif inp == 9:
            if self.x[4][4] == " ":
                self.x[4][4] = s
                self.MoveCount += 1
                return True
            else:
                print("Occupied spot")
                return False

        else:
            print("The number you entered was out of the board range.")


    def Turns(self):

        if self.CurrentPlayerIndex == 0:
            self.CurrentPlayerIndex = 1
        else:
            self.CurrentPlayerIndex = 0

        return self.CurrentPlayerIndex



    def CurrentPlayer(self):
        return self.Players[self.CurrentPlayerIndex]



    def Win(self):
        for i in [0, 2, 4]:
            if self.x[i][0] == self.x[i][2] == self.x[i][4] != " ":
                return self.x[i][0]

            if self.x[0][i] == self.x[2][i] == self.x[4][i] != " ":
                return self.x[0][i]
            
        
        if self.x[0][0] == self.x[2][2] == self.x[4][4] != " ":
            return self.x[0][0]
        if self.x[0][4] == self.x[2][2] == self.x[4][0] != " ":
            return self.x[0][4]
        return None

        

    def Draw(self):
        if self.MoveCount == 9 and self.Win() == None :
            print("It is a draw!")
            return True
            


    #def Replay(self):
        #r = input("Press R to play again or Type ESC to exit.")
        #if r.upper() == "R" or "ESC" :
            #return r

    def Replay(self):
        r = input("Press Anything to play again or type ESC to exit: ").upper()
        return r   

    def Reset(self):
        self.x = [
                     [' ','|',' ','|',' '],
                     ['-','-','-','-','-'],
                     [' ','|',' ','|',' '],
                     ['-','-','-','-','-'],
                     [' ','|',' ','|',' ']
                 ]
        self.CurrentPlayerIndex = 0
        self.MoveCount = 0



def clear_screen():
    print("\033[H\033[J", end="")

print("Welcome to TicTacToe")

n = input("Player one, Enter your name:")
name1 = n

s = ''
while s not in ['X','x','O','o']:
    s = input("Player one, Choose your symbol, X or O :").upper()

    if s == "X" or s == "O" :
        symbol1 = s
        P1 = Player(name1,symbol1)
        print(P1.name)
        print(P1.symbol)
        break

else:
     print("Wrong symbol entered, enter either an X or an O.")


n = input("Player two, Enter your name:")
name2 = n

if s == "X":
    print("Player two, your symbol is 'O'")
    symbol2 = "O"
else:
    print("Player two, your symbol is 'X'")
    symbol2 = "X"

P2 = Player(name2,symbol2)



g1 = Game(P1,P2)

while True:

    while True:

        x = 10

        g1.GameBoard()

        if g1.Win() != None:
            break

        if g1.Draw():
            break

        

        try :
         x = int(input("Make a move, from 1 to 9, top-left to bottom-right :"))

         

        except :
            print("Wrong input")
                

        clear_screen()
    
        current = g1.CurrentPlayer()

        if g1.Moves(x,current.symbol):

            g1.Turns()

            

    if P1.symbol == g1.Win():
        print(f"Player {P1.name} has Won!!!")
    if P2.symbol == g1.Win():
        print(f"Player {P2.name} has Won!!!")

    if g1.Replay() == "ESC" :
        break
    else:
        g1.Reset()
    

    


