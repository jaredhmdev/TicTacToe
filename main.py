from random import randrange

def DisplayBoard(board):
    # La función acepta un parámetro el cual contiene el estado actual del tablero
    # y lo muestra en la consola con bordes.
    line = "+---+---+---+"
    for row in board:
        print(line)
        print(f"| {row[0]} | {row[1]} | {row[2]} |")
    print(line)


def EnterMove(board):
    # La función acepta el estado actual del tablero y pregunta al usuario acerca de su movimiento, 
    # verifica la entrada y actualiza el tablero acorde a la decisión del usuario.
    while True:
        move = input("Ingrese su movimiento (1-9): ")
        if move.isdigit() and int(move) in range(1, 10):
            move = int(move)
            freeFields = MakeListOfFreeFields(board)
            if ((move - 1) // 3, (move - 1) % 3) in freeFields:
                board[(move - 1) // 3][(move - 1) % 3] = "O"
                break
            else:
                print("Esa posición ya está ocupada. Intente de nuevo.")
        else:
            print("Entrada inválida. Por favor ingrese un número del 1 al 9.")

def MakeListOfFreeFields(board):
    # La función examina el tablero y construye una lista de todos los cuadros vacíos.
    # La lista esta compuesta por tuplas, cada tupla es un par de números que indican la fila y columna.
    freeFields = []
    for row in range(3):
        for col in range(3):
            if board[row][col] not in ["X", "O"]:
                freeFields.append((row, col))
    return freeFields

def VictoryFor(board, sign):
    # La función analiza el estatus del tablero para verificar si
    # el jugador que utiliza las 'O's o las 'X's ha ganado el juego.
    result = False
    for i in range(3):
        if board[i][0] == board[i][1] == board[i][2] == sign:
            result = True
            break
        if board[0][i] == board[1][i] == board[2][i] == sign:
            result = True
            break
    if board[0][0] == board[1][1] == board[2][2] == sign:
        result = True
    if board[0][2] == board[1][1] == board[2][0] == sign:
        result = True
    if result:
        if sign == "O":
            print("¡Felicidades! Has ganado.")
        else:
            print("La máquina ha ganado. Mejor suerte la próxima vez.")
    return result

def DrawMove(board):
    # La función dibuja el movimiento de la máquina y actualiza el tablero.
    freeFields = MakeListOfFreeFields(board)
    if freeFields:
        move = randrange(len(freeFields))
        row, col = freeFields[move]
        board[row][col] = "X"


def main():
    print("Bienvenido al juego de Tic Tac Toe!")
    board = [["1", "2", "3"], ["4", "X", "6"], ["7", "8", "9"]]
    endGame = False
    print("El tablero inicial es:")
    DisplayBoard(board)

    while endGame == False:
        print("Turno del jugador...")
        EnterMove(board)
        DisplayBoard(board)
        print("Turno de la máquina...")
        endGame = VictoryFor(board, "O")
        if not endGame:
            DrawMove(board)
            DisplayBoard(board)
            endGame = VictoryFor(board, "X")


if __name__ == "__main__":
    main()