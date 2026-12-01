# --- Pass 1: count the non-blank lines ---
n = 0
f = open("Day1/input.txt", "r")
for line in f:
    if line.strip() != "":
        n = n + 1
    #end if
#next line
f.close()

# --- Declare the arrays at exactly the size needed ---
numbers = [0] * n
values = [0] * n
counts = [0] * n
used = [False] * n
chosen = [0] * 3

distinct = 0             # how many slots of values[] / counts[] are in use

# --- Pass 2: load the data into numbers[] ---
i = 0
f = open("Day1/input.txt", "r")
for line in f:
    if line.strip() != "":
        numbers[i] = int(line)
        i = i + 1
    #end if
#next line
f.close()

# --- Insertion sort, so equal values end up adjacent ---
for i in range(1, n):
    current = numbers[i]
    j = i - 1
    while j >= 0 and numbers[j] > current:
        numbers[j + 1] = numbers[j]
        j = j - 1
    #end while
    numbers[j + 1] = current
#next i

# --- Count runs of equal values into values[] and counts[] ---
for i in range(n):
    if distinct > 0 and values[distinct - 1] == numbers[i]:
        counts[distinct - 1] = counts[distinct - 1] + 1
    else:
        values[distinct] = numbers[i]
        counts[distinct] = 1
        distinct = distinct + 1
    #end if
#next i

# --- Select three values by count ---
def pick_three(want_largest):
    for i in range(distinct):
        used[i] = False
    #next i

    for k in range(3):
        best = -1
        for i in range(distinct):
            if not used[i]:
                if best == -1:
                    best = i
                elif want_largest and counts[i] > counts[best]:
                    best = i
                elif (not want_largest) and counts[i] < counts[best]:
                    best = i
                #end if
            #end if
        #next i
        used[best] = True
        chosen[k] = values[best]
    #next k
#end function

def product_of_chosen():
    result = 1
    for k in range(3):
        result = result * chosen[k]
    #next k
    return result
#end function

# --- Output ---
if distinct < 3:
    print("Error: need at least three distinct numbers")
else:
    pick_three(True)
    print("Most Common:", product_of_chosen())
    pick_three(False)
    print("Least Common:", product_of_chosen())
#end if