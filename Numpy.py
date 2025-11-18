import numpy as np
from numpy.random import randint #can use in code without typing out all the time

#NUMPY ARRAYS cast lists and matricis to np
my_list = [1, 2, 3]
arr = np.array(my_list) #array([1, 2, 3])

my_mat = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
arr = np.array(my_mat)

np.arange(0, 10, 1) # npy array 0-9 (beginning, amount of steps, step size)
np.zeros(3) #floats
np.zeros((2, 3)) #matrix 2 rows, 3 columns
np.ones((3, 4)) #matrix 3 rows, 4 columns
np.linspace(0, 5, 10) #10 evenly spaced points from 0 to 5 (start, stop, number of points), 1 dimensional

#identity matrix
np.eye(4) #4x4
#arrays of random numbers
np.random.rand(5) #random numbers from 0 to 1
np.random.rand(5,5) #matrix version
np.random.randn(4, 4) #standard normal distribution(Gaussian Distribution), mean of 0, standard deviation of 1
#What is this? generate a float between 0 and 1 (uniform distribution) ->(Box-Muller or Ziggurat Algorithm) ->
#example: Uniform 1: 0.15 uniform 2: 0.985 Z1 = sqrt(-2ln(U1)) * cos(2piU2) and Z2 = sqrt(-2ln(U1)) * sin(2piU2)  = -2.133
#this generates two numbers, if you request an odd number, it will stockpile the extra generated number

np.random.randint(1, 100, 10) #random int 1-99 with the size of 10

arr = np.arange(25)
ranarr = np.random.randint(0, 50, 10)

arr.reshape(5, 5) #reshape into matrix, error if can't fill matrix, note: fills row by row

ranarr.max() #returns max value of array
ranarr.min() #returns min value of array
ranarr.argmax() #returns index of max value C++ ah XD
ranarr.argmin() #returns index of min value

#arr.shape() #returns shape (25,) one dimensional (5, 5) two-dimensional

arr.dtype #returns data type

#INDEXING AND SELECTION
arr = np.arange(0, 11)
arr[8] # = 8
arr[1:5] # = array([1, 2, 3, 4])
arr[:6] # = array([0, 1, 2, 3, 4, 5]) #everything up to index 6
arr[5:] # = array([5, 6, 7, 8, 9, 10]) #index 5 and beyond
arr[0:5] = 100 # = set first 5 indexes to 100 "broadcast"
slice_of_arr = arr[0:6]
slice_of_arr[:] = 99 #set all values to 99, also sets original arr values to 99 "it's a reference to part of the array"
arr_copy = arr.copy()
arr_copy[:] = 100
#indexing a 2d array
arr_2d = np.array([[5, 10, 15], [20, 25, 30], [35, 40, 45]])
arr_2d[0][0] # = 5 row, column  double bracket notation
arr_2d[0, 0] # = 5 row, column single bracket notation recommended
arr_2d[:2, 1:] # = [[10, 15], [25, 30]] everything up to row 2(no include), everything from one to the end (include)
# print(arr_2d[2, 1:])
# print(arr_2d[1, :2]) #bit of slice grabbing practice
#conditional selection
arr = np.arange(1, 11)
bool_arr = arr > 5 #an array of true and false based off the conditional and the value at that index
arr[bool_arr] # = array([6, 7, 8, 9, 10]) conditionally get values that returned true
arr[arr>5] #doing this much faster
arr[arr<3] #another example, does not change the actual array

arr_2d = np.arange(50).reshape(5, 10)
#try to grab 36 through 39, 10 through 13, and 32 through 34
# print(arr_2d[3, 6:]) #correct
# print(arr_2d[1, :4]) #correct
# print(arr_2d[3, 2:4]) #failed! choose number to end at/won't get grabbed which is 5!, this follows with "up to" logic
# print(arr_2d[3, 2:5]) #correct!

#NUMPY OPERATIONS
#array with array operations
arr = np.arange(0, 11) #0-10
arr + arr #add array to itself at each index
arr - arr #subtract array from itself at each index (0)
arr * arr #multiply array by itself at each index
arr - 100 #subtract 100 from every element in the array
arr / arr #zero division error at index 0, numpy will only warn, still get an output (in this case null, if it was 1/0 it would be infinity
arr ** 2 #exponent
#universal array functions
np.sqrt(arr) #sq rt of everything in the array
np.exp(arr) #calculate exponential for each
np.max(arr) #max of array
arr.min() #same thing
np.sin(arr) #pass every element into sin, lots of functions

#EXERCISES
arr = np.zeros(10) #create an array of 10 zeros
arr = np.ones(10) #create an array of 10 ones
arr = np.ones(10) * 5 #create an array of 10 fives
arr = np.arange(10, 51) #create an array of integers from 10 to 50
#wrong arr = np.arange(10, 51) % 2 == 0 #create an array of even integers from 10 to 50 creates boolean array
arr = np.arange(10, 51, 2) #create an array of even integers from 10 to 50 (step 2)
arr = np.arange(0, 9).reshape(3, 3) #create a 3x3 matrix
arr = np.identity(3) #create a 3x3 identity matrix)
num = np.random.rand(1) #create a random number between 0 and 1 note: argument is simply amount
arr = np.random.randn(5, 5) #generate an array of 25 random numbers sampled from a standar normal deviation (i.e. randn)
arr = np.linspace(0, 1, 100) #create specific matrix
arr = np.arange(1, 101).reshape(10, 10) / 100 #create specific matrix, reshape seems to be best for creating matrix
arr = np.linspace(0, 1, 20) #create an array of 20 linearly spaced points between 0 and 1
#print(arr)

#indexing
mat = np.arange(1, 26).reshape(5, 5)
sub_mat = mat[2:, 1:] #matrix grab
sub_mat = mat[3, 4] #just the 20
sub_mat = mat[:3, 1] #subsection
sub_mat = mat[4] #last row
sub_mat = mat[3:] #last two rows there anser mat[3:5, :] kind of overcomplicated but could be different
print(sub_mat)

#array operations
mat.sum() #sum of all values in mat
mat.std() #get standar deviation of all values in mat
mat.sum(axis=0) #tells numpy to do operations down the columns axis= 1, the rows






