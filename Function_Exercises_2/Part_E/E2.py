

x = 10 # outside th function so a global variable
def show(): 
    x = 5  #local variable created inside the function
    print("inside:", x) 


show() 
print("outside:", x) #python will first run local then global variable

    