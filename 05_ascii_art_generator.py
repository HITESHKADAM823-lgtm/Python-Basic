"""Print a big block-letter banner from your text."""
font = {
"A":[" A ","A A","AAA","A A","A A"], "B":["BB ","B B","BB ","B B","BB "],
"C":[" CC","C  ","C  ","C  "," CC"], "D":["DD ","D D","D D","D D","DD "],
"E":["EEE","E  ","EE ","E  ","EEE"], "F":["FFF","F  ","FF ","F  ","F  "],
"G":[" GG","G  ","G G","G G"," GG"], "H":["H H","H H","HHH","H H","H H"],
"I":["III"," I "," I "," I ","III"], "J":[" JJ","  J","  J","J J"," JJ"],
"K":["K K","KK ","K  ","KK ","K K"], "L":["L  ","L  ","L  ","L  ","LLL"],
"M":["M M","MMM","M M","M M","M M"], "N":["N N","NNN","NNN","N N","N N"],
"O":["OOO","O O","O O","O O","OOO"], "P":["PP ","P P","PP ","P  ","P  "],
"Q":["QQQ","Q Q","Q Q","QQQ","  Q"], "R":["RR ","R R","RR ","R R","R R"],
"S":[" SS","S  "," SS","  S","SS "], "T":["TTT"," T "," T "," T "," T "],
"U":["U U","U U","U U","U U","UUU"], "V":["V V","V V","V V","V V"," V "],
"W":["W W","W W","W W","WWW","W W"], "X":["X X","X X"," X ","X X","X X"],
"Y":["Y Y","Y Y"," Y "," Y "," Y "], "Z":["ZZZ","  Z"," Z ","Z  ","ZZZ"],
" ":["   "]*5, "!":[" ! "," ! "," ! ","   "," ! "]
}
text = input("Enter a short message (A-Z and !): ").upper()[:20]
for row in range(5):
    print("  ".join(font.get(ch, ["???"]*5)[row] for ch in text))
