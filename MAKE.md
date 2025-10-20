# Time Tracker APP!

### Github: Anemosalo

### EDX: Anemosalo

### Video Demo: https://youtu.be/ymqDXWlN8J0

### Description:

This project is a personal time tracker that helps keep track of what you do throught the day and
how much work you put into what things.
It lets you for whichever activity you chose to keep track of how much time you spent
doing that activity. For example you can set a timer to study math and stop when the timer
runs out or if you want to finish earlier just press Ctrl+C and get out early while
still saving the time you had completed in the task.
What made me make this specific app was the fact that in my own life i really am not sure
how i spent my time exactly and how its distributed among various activities. This could be
a step to improve that!

Now for the functionality of this project:

1. timerapp.py:

   Here is all the code writen to make the app work and it consists of the functions: 1) main () which handles what to do based on the user. For example seeing stats or starting a new timer. 2) start_sess() which handles all the timer logic and saves in the database with the help of: 3) logger() which opens our database.csv file which contains all our data about categories and time spent on each. 4) clear() which uses the os lib in order to clear the terminal whenever the user moves to a different
   activity of the app making it more clean. 5) stats() which reads the database.csv file and outputs sorted by date and category times to the user 6) sort() which helps stats() sort our data nicely so that we can see it better on the graph 7) data_cruncher() which manages the takes as input the Data of the csv and outputs back the coresponding date sorted and category sorted lists. 8) graph() which handles making a graph.png image that shows the stats sorted by category
   9)calc_m() that takes as input the users input for the timer countdown and converts it to minutes

2. database.csv:
   Here all the data that is needed is stored which is date , time , category and time spent in timer
3. graph.png:
   This is an image that when opened shows the data sorted by category and updates each time the graph choice
   is selected
4. test_project.py:
   This is a testing file for timerapp.py that uses both basic assertion and value error errors.
