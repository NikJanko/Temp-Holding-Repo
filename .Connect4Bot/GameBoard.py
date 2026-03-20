"""
class GameBoard -
@param 1 - The size of the game board (i.e., 3x3 for tic-tac-toe. or 7x6 for connect four)
"""
class GameBoard:

	# Let's start with simple TTT
	def __init__(self, sizew, sizeh):
		self.sizew = sizew
		self.sizeh = sizeh
		self.board = [['-' for i in range(self.sizew)] for j in range(self.sizeh)]
		self.isFirstPlayersTurn = True
		self.playerCharacters = ['O', 'X']
		self.game_Info()
		self.print_Board()

	def game_Info(self):
		print("\033[92m" + f"Game Board Inquiry: \nSize (w, h): ({self.sizew}, {self.sizeh})", end="\n", flush=False)
		print(f"GameBoard allocated memory position: {self}" + f"\033[0m", end="\n", flush=False)


	def print_Board(self):
		for row in self.board:
			for cell in row:
				print(cell, end=" ", flush=False)
			print("\n", end="", flush=False)


	def legal_move(self, pos):
		if self.board[pos[0]][pos[1]] != "-":
			return False
		else:
			self.update_Board(pos)
			return True


	def update_Board(self, pos):
		self.board[pos[0]][pos[1]] = self.playerCharacters[self.isFirstPlayersTurn]


	def test(self):



def main():
	GameBoard(3,3)
	return

main()