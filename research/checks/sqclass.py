# Test the file's step-4 justification: "(1+4t) ≡ (1+2t)^2 mod 8" and
# "square classes mod 8 are insensitive to 1+4Z_2 factors".
print("t : 1+4t mod8 , (1+2t)^2 mod8 , equal? , is(1+4t) a square mod8?")
for t in range(8):
    a=(1+4*t)%8; b=((1+2*t)**2)%8
    sq = a in {1}   # odd squares are ≡1 mod 8
    print(f" {t}: {a} , {b} , {a==b} , {sq}")
# square class of a unit v mod 8 = v itself (since (Z/8)^x squares are all 1);
# does multiplying by (1+4t), t odd, change whether something is a square?
print("\n5 = 1+4*1 is a square mod 8?", 5 in {1})
print("So a 1+4Z_2 factor with t odd sends class 1 -> class 5 (square -> non-square).")
