import time
import math

MAP = {}
LAYER = ["#"]
GROUPS = {}

def getLayer():
    return LAYER[0]

def setLayer(layer):
    LAYER[0] = layer

def render(x,y):
    MAP['#']=[]
    setLayer('#')
    q = ""
    for o in range(x):
        q += " "

    for i in range(y):
        MAP[getLayer()].append(q)

def new_layer(name):
    if name not in MAP:
        MAP[name]=[]
        A = MAP[name]
        q = ""
        for o in range(len(MAP["#"][0])):
            q += " "

        for i in range(len(MAP['#'])):
            MAP[name].append(q)

def debuglayer():
    print('\033c', end='')
    print("="*(len(MAP['#'][0])+2))
    for i in range(len(MAP['#'])):
        print("|"+MAP[getLayer()][i]+"|")
    print("="*(len(MAP['#'][0])+2))

def refresh():
    O = []
    j=''
    for i in range(len(MAP["#"][0])):
        j += " "

    for i in range(len(MAP['#'])):
        O.append(j)

    for a in MAP.values(): #dict
        for i in range(len(a)): #list in dict
            for o in range(len(a[i])): # str in list
                if a[i][o] != ' ':
                    O[i] = O[i][:o]+a[i][o]+O[i][o+1:]

    print('\033c', end='') # Copilot cooked here
    
    print('\r'+"="*(len(O[0])+2))
    for i in range(len(O)):
        print("|"+O[i]+"|")
    print("="*(len(O[0])+2))

def Insert(x,y,c):

    try:
        w=MAP[getLayer()][y]
        w = w[:x] + str(c) + w[x+1:]
        MAP[getLayer()].pop(y)
        MAP[getLayer()].insert(y,w)
    except IndexError:
        pass

def fill(starting_x,starting_y,finish_x,finish_y,char="#",mode=1,outlines=None,corners=None):

    x1 = int(starting_x)
    y1 = int(starting_y)
    x2 = int(finish_x)
    y2 = int(finish_y)
    c = char
    m = mode

    if x1 > x2:
        x1,x2 = x2,x1
    if y1 > y2:
        y1,y2 = y2,y1

    if m in (1,"Solid","solid"):

        for Y in range(y2-y1):
            for X in range(x2-x1):
                Insert(X+x1,Y+y1,char)

    elif m in (2,"Outline","outline","border","frame") or outlines:

        if outlines:
            if len(outlines) == 1:
                left, right, top, botton = char, char, char, char
            if len(outlines) == 2:
                left, right = outlines[0], outlines[0]
                top, bottom = outlines[1], outlines[1]
            elif len(outlines) == 4:
                left, right, top, bottom = outlines[0], outlines[1], outlines[2], outlines[3]
        else:
            left = char
            right = char
            top = char
            botton = char

        for X in range(x2-x1):
            Insert(X+x1,y1,top)
        for Y in range(y2-y1):
            Insert(x1,Y+y1,left)
            Insert(x2,Y+y1,right)
        for X in range(x2-x1+1):
            Insert(X+x1,y2,bottom)

    if corners:
        if len(corners) == 4:
            Insert(x1, y1, corners[0])
            Insert(x2, y1, corners[1])
            Insert(x1, y2, corners[2])
            Insert(x2, y2, corners[3])
        elif len(corners) == 2:
            Insert(x1, y1, corners[0])
            Insert(x2, y1, corners[0])
            Insert(x1, y2, corners[1])
            Insert(x2, y2, corners[1])
        elif len(corners) == 1:
            Insert(x1, y1, corners[0])
            Insert(x2, y1, corners[0])
            Insert(x1, y2, corners[0])
            Insert(x2, y2, corners[0])

def text(x,y,max_x,c):
    C=c
    L=[]
    D=''
    
    L=C.split()
    i=0
    e=False
    while i < len(L)-1:
        if len(L[i])+1+len(L[i+1]) < max_x:
            L[i]= L[i]+" "+L[i+1]
            L.pop(i+1)
        else:
            i += 1
    e=True
    i=0
    while e:
        if len(L[i]) > max_x:
            L.insert(i+1,L[i][max_x:])
            L[i] = L[i][:max_x]
        i+=1
        if i == len(L):
            e=False

    if len(L) > len(MAP[getLayer()])-y:
        while len(L) > len(MAP[getLayer()])-y:
            L.pop(len(L)-1)
        L[len(L)-1]=L[len(L)-1][:len(L)-6]+'...'
            
    o=0
    for Y in range(len(L)):
        for X in range(len(L[Y])):
            Insert(X+x,Y+y,L[Y][X])

def line(X1,Y1,X2,Y2,c):
    
    x1 = X1
    x2 = X2
    y1 = Y1
    y2 = Y2

    xDis = abs(x2 - x1)
    yDis = abs(y2 - y1)

    try:
        Div = yDis/xDis
    except ZeroDivisionError:
        Div = 0

    if xDis == 0 and yDis == 0:
        Insert(X1,Y1,c)
    elif xDis == 0:
        for y in range(Y1,Y2):
            Insert(X1,y,c)
    elif yDis == 0:
        for x in range(X1,X2):
            Insert(x,Y1,c)
    else:
        for x in range(x1,x2):
            y = Div * (x - x1) + x1
            Insert(x,round(y),c)

        if yDis < xDis:
            if x1 > x2:
                for x in range(x2,x1):
                    y = Div * (x - x2) + y1
                    Insert(x,round(y),c)
            else:
                Insert(0,0, "$")
                for x in range(x1,x2):
                    y = Div * (x - x1) + y1
                    Insert(x,round(y),c)
        else:
            if y1 > y2:
                for y in range(y1, y2):
                    x = Div * (y + y1) + x1
                    Insert(round(x),y,c)
            else:
                for y in range(y1, y2):
                    x = Div * (y - y1) + x1
                    Insert(round(x),y,c)
    
    # algo snatched from https://en.wikipedia.org/wiki/Line_drawing_algorithm

def group(starting_x, starting_y, finish_x, finish_y, name):

    x1 = starting_x
    y1 = starting_y
    x2 = finish_x
    y2 = finish_y

    LAYER = getLayer()

    if starting_x > finish_x:
        x1 = finish_x
        x2 = starting_x

    if starting_y > finish_y:
        y1 = finish_y
        y2 = starting_y

    xw = x2-x1
    xh = y2-y1

    if name in GROUPS:
        GROUPS.pop(name)

    # create the group and declare a list

    GROUPS[name] = {}
    GROUPS[name]["MAP"] = []
    GROUPS[name]["pos"] = (x1,y1)

    # add selected image to the group
    for i in range(xh+1):
        GROUPS[name]["MAP"].append(MAP[getLayer()][i+y1][x1:x2+1])

    GROUPS[name]["size"] = (len(GROUPS[name]["MAP"][0]), len(GROUPS[name]["MAP"]))

def insertGroup(group_name,starting_x,starting_y):
    n = group_name
    x = starting_x
    y = starting_y

    stageW = len(MAP[getLayer()][0])
    stageH = len(MAP[getLayer()])

    if n in GROUPS:

        if GROUPS[n]["pos"] == ('',''):
            GROUPS[n]["pos"] = (x,y)
        
        height = GROUPS[n]["size"][1]
        width = GROUPS[n]["size"][0]

        for Y in range(height):
            for X in range(width):
                if X+x >= 0 and X+x < stageW and Y+y >= 0 and Y+y < stageH:
                    try:
                        Insert(X+x,Y+y,GROUPS[n]["MAP"][Y][X])
                    except:
                        pass

def moveGroup(name,by_X,by_Y):
    # just so i dont have to type the same shit all the time
    a = GROUPS[name]
    
    # move the group

    # errase the previous position of the group
    fill(a["pos"][0], a["pos"][1], a["size"][0]+a["pos"][0], a["size"][1]+a["pos"][1], " ",1)
    #    X pos        Y pos        width                     height

    # insert to the new changed position
    insertGroup(name,a["pos"][0]+by_X,a["pos"][1]+by_Y)

    a["pos"]=(
        a["pos"][0]+by_X,
        a["pos"][1]+by_Y
              )

def setGroupPos(name, X, Y):

    a = GROUPS[name]


    # errase the previous position of the group
    fill(a["pos"][0], a["pos"][1], a["size"][0]+a["pos"][0], a["size"][1]+a["pos"][1], " ",1)
    #    X pos        Y pos        width                     height

    # update group attribures

    a["pos"]=(X, Y)

    # insert to the new position
    insertGroup(name,a["pos"][0],a["pos"][1])

def importGroup(name, file):
    
    try:
        file = open(file)
        image = file.read().splitlines()

        # get width and height

        width = 0
        height = len(image)
        
        for i in range(len(image)):
            if len(image[i]) > width:
                width = len(image[i])

        # enlongate shorter x elements

        for i in range(len(image)):

            if len(image[i]) < width:
                image[i] += " "*(width - len(image[i]))

        # put in the group dict

        GROUPS[name] = {}
        GROUPS[name]["MAP"] = image
        GROUPS[name]["size"] = (width, height)
        GROUPS[name]["pos"] = ("","")
        
    finally:
        file.close()

def touchingGroups(group_A,group_B):

    # check if groups even exist
    try:
        group1 = GROUPS[group_A]
    except:
        print(f"Group {group_A} is not declared")
    try:
        group2 = GROUPS[group_B]
    except:
        print(f"Group {group_B} is not declared")
        
    # if groups exist, continue
    if group1 and group2:
        # declare group 1 properties
        group1_startingX = group1["pos"][0]
        group1_finishX = group1["pos"][0] + group1["size"][0]
        group1_startingY = group1["pos"][1]
        group1_finishY = group1["pos"][1] + group1["size"][1]
        # declare group 2 properties
        group2_startingX = group2["pos"][0]
        group2_finishX = group2["pos"][0] + group2["size"][0]
        group2_startingY = group2["pos"][1]
        group2_finishY = group2["pos"][1] + group2["size"][1]
        # return the logic output
        return (group1_startingX < group2_finishX and group1_startingY < group2_finishY) and (group1_finishX > group2_startingX and group1_finishY > group2_startingY)












