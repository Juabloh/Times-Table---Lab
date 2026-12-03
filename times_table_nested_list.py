# Create a nested list where each element is a times table for one number
# In this exercise we're building the timetable for 2 to 4 from 2 to 8 inclusive
# Ther result will be something like
# [[4,6,8,...,16],[6,9,...,24],[8,12,16,...,32]]
# This code has been edited by Wesmond Samuels. GO ME
cntr1=2 # Used to track outer loop, timetables for numbers 2, 3 and 4 only
outer=[] # Main nested list containing timetable for the three numbers above
while cntr1 <= 4:
    cntr2=2 # To track inner loop, timestable for each number above but only from 2 to 8
    inner=[] # List item of outer containig the above
    while cntr2 <= 8: # Inner loop to multiply each number in outer loop by 2, 3, ..., up to 8
        inner.append(cntr1 * cntr2) # building inner list as above
        cntr2+=1
    outer.append(inner) # Adding the completed inner list to outer (nested) list as a list element
    # printing while buuilding outer list, or you can print later, see below
    print("Timestable for",cntr1,"from 2 to 8 only: ",inner,)
    cntr1+=1
# Accessing and printing outer nested list elements after it has been completed; nicer output    
cntr=0
oNum=2
print()
while cntr < len(outer):
    print('Times table for',oNum)
    iNum=2
    for num in outer[cntr]:
        print(oNum,'x',iNum,'=',num)
        iNum+=1
    print()
    cntr+=1
    oNum+=1

    
