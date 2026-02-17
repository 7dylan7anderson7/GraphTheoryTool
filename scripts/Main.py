#Reads a file from graphs folder and calculates fastest route between any two vertices


#Declare variables
NumVert = 0
StartVert = 0
EndVert = 0
TotalDistance = 0

#Read graph csv file
CurrentGraph = open("SimpleGraph1.csv")

#Parse data in file
RowCounter = 0
ArrayLCounter = 0
for line in CurrentGraph:
    RowCounter = RowCounter + 1

#Fill a local matrix with the graph data
GraphArray = [0] * RowCounter #Create an array the same size as the one in the graph file
CurrentGraph = open("SimpleGraph1.csv") #Reopening graph to run for line again
for line in CurrentGraph:
    GraphArray[ArrayLCounter] = line
    ArrayLCounter = ArrayLCounter + 1

#List the vertices in the graph
#Prompt user for what two vertices they want to calculate the shortest path for
NumVert = RowCounter - 1
print("There are " + str(NumVert) + " vertices in the graph")
#Prompt user for starting vertex
print("From vertices 0 to " + str(NumVert-1) + " which vertex would you like to calculate a route FROM?")
try:
    StartVert = int(input())
except ValueError:
    print("Sorry, you must enter the vertex as an integer!")
#Prompt user for ending vertex
print("From vertices 0 to " + str(NumVert-1) + " which vertex would you like to calculate a route TO?")
try:
    EndVert = int(input())
except ValueError:
    print("Sorry, you must enter the vertex as an integer!")
print("\n")



#Use Dijkstra's algorithm to compute the shortest path between two nodes
#Handle the exceptions for no path

#Output the shortest path and total distance