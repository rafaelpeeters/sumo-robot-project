import math

def substractVectors(v1,v2):
    v3 = [0,0,0]
    v3[0] = v2[0]-v1[0]
    v3[1] = v2[1]-v1[1]
    #   v3[2] = v1[0]*v2[1] - v1[1]*v2[0] 
    return v3

def scalarProduct(v1,v2):
    tempScalar = v1[0]*v2[0] + v1[1]*v2[1] + v1[2]*v2[2]
    return tempScalar

def vectorialProduct(v1,v2):
    v3 = [0,0,0]
    v3[0] = v1[1]*v2[2] - v1[2]*v2[1]
    v3[1] = v1[2]*v2[0] - v1[0]*v2[2] 
    v3[2] = v1[0]*v2[1] - v1[1]*v2[0] 
    return v3

def vectorialRoughNorm(v):
    return (abs(v[0]) + abs(v[1]) + abs(v[2]))

def vectorialNorm(v):
    return math.sqrt((abs(v[0])*abs(v[0]) + abs(v[1])*abs(v[1]) + abs(v[2])*abs(v[2])))

def angleRad(V1,V2):
    if len(V1) < 3: V1.append(0)
    if len(V2) < 3: V2.append(0) 
    vectPro = vectorialProduct(V1,V2)
    vectProNorm = vectorialNorm(vectPro) 
    v1Norm =vectorialNorm(V1)
    v2Norm =vectorialNorm(V2) 
    if (v2Norm*v1Norm < vectProNorm): angle = math.pi/2
    else: angle = math.asin(vectProNorm/(v1Norm*v2Norm))
    if scalarProduct(V1,V2) < 0: angle = angle + math.pi/2
    if (vectPro[2] < 0): angle = -angle
    return angle
