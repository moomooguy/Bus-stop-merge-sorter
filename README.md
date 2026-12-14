# Algorithm Name
-Bus stops merge sorter
-Scenario: Bus shuttle crowd ranking
-Uses: Merge sort, because it can easily check the crowd counts to sort them out. 
## Demo video/gif/screenshot of test
-testing invalid value inputs
![-](images/image%20copy%202.png)
-testing if the sorting works
-at first it wasn't working due to some errors but had no captured footage
![-](images/Screenshot%202026-12-13%20at%202.55.02 PM.png)
![-](images/image.png)
-extra shuttle recommendation is working, as well as the visualization. i had to go back to fix things multiple times for example when the text displayed without some spacebars.
![-](images/image%20copy.png)
## Problem Breakdown & Computational Thinking
-program must identify which stops have the most people to decide where to have additional shuttle service.
-the program accepts entered bus stop names with their crowd counts, ranks them from highest to lowest using merge sort, then recommends an extra shuttle for the stop with the highest count.
-decomposition: divided the project into smaller tasks-input collection, data storage, sorting, etc
-pattern recognition: merge sort repeatedly follows the same process to recursively sort
-abstraction: the program only cares about two things, the name of a bus stop and its crowd count.
-algorithm design: gets inputs, sorts the info, then outputs a sorted list (and recommends extra shuttle)


## Steps to Run
-clear unwanted stops
-input bus stop names with their crowd counts
-press 'rank stops' to see ranked list of the stops
render link: https://bus-stop-merge-sorter.onrender.com
github link: https://github.com/moomooguy/Bus-stop-merge-sorter
## Author & AI Acknowledgment
I used ai to correct my code, as well as to remind me of any niche details that might be missed