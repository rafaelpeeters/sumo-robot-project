import vectorLab as vct
# [x,Y]
p2 = [7,6]
p1 = [4,3]

p4 = [1,9]
p3 = [4,6]

p6 = [8,1]
p5 = [6,3]

p8 = [5,0]
p7 = [5,2]

p10 = [1,5]
p9 = [3,5]

a = [p2_elt - p1_elt for p2_elt, p1_elt in zip(p2, p1)]
b = [p4_elt - p3_elt for p4_elt, p3_elt in zip(p4, p3)]
c = [p6_elt - p5_elt for p6_elt, p5_elt in zip(p6, p5)]
d = [p8_elt - p7_elt for p8_elt, p7_elt in zip(p8, p7)]
e = [p10_elt - p9_elt for p10_elt, p9_elt in zip(p10, p9)]

a.append(0)
b.append(0)
c.append(0)
d.append(0)
e.append(0)

print("a = ",a)
print("b = ",b)
print("c = ",c)
aVb = vct.vectorialProduct(a,b)
print("aVb =" , aVb)
aStarb = vct.scalarProduct(a,b)
print(" aStarb =" , aStarb)
angleaVb = vct.angleRad(a,b)
print ("angleaVb = ", angleaVb)

aVc = vct.vectorialProduct(a,c)
print("aVc =", aVc)

angleaVc = vct.angleRad(a,c)
print ("angleaVc = ", angleaVc)


aVd = vct.vectorialProduct(a,d)
print("aVd =", aVd)
angleaVd = vct.angleRad(a,d)
print ("angleaVd = ", angleaVd)


aVe = vct.vectorialProduct(a,e)
print("aVe =", aVe)
angleaVe = vct.angleRad(a,e)
print ("angleaVe = ", angleaVe)

R = [2,0,0]
print("R =", R)
T1 = [6,-3,0]
print("T1 = ", T1)
T2 = [-3, -4, 0]
print("T2 = ", T2)
angleRVT1 = vct.angleRad(R,T1)
print ("angleRVT1 = ", angleRVT1)
angleRVT2 = vct.angleRad(R,T2)
print ("angleRVT2 = ", angleRVT2)

myRobot1 = [-23,19,0] # 355 - 378, 136 - 117, 0
print("my R =", myRobot1)
myTarget1 = [153,166,0] # 520 - 367, 293 - 127, 0 
print("my T = ", myTarget1)
anglemyRVmyT1 = vct.angleRad(myRobot1,myTarget1)
print ("anglemyRVmyT1 = ", anglemyRVmyT1)

myRobot2 = [-28,-13,0] # 355 - 378, 136 - 117, 0
print("my R =", myRobot2)
myTarget2 = [-228,-125,0] # 520 - 367, 293 - 127, 0 
print("my T = ", myTarget2)
anglemyRVmyT2 = vct.angleRad(myRobot2,myTarget2)
print ("anglemyRVmyT1 = ", anglemyRVmyT2)

