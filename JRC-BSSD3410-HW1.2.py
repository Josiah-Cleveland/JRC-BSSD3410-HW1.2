'''
Josiah Cleveland
Homework 1.2
BSSD 3410 (Applied Algorithms & Architecture)
25 August 2025

We will use an API to look up 2 addresses and get their lat & long
coordinates. Then we'll adapt a formula from the internet to our
code so that we can calculate the unobstructed (as-the-crow-flies)
distance between the 2 locations

1) Combine distance code with selection sort algorithm
2) Programmatically find the distance between the museum and 5
   other locations of your choosing. Save those locations in a
   list, and sort the list from shortest to longest using
   selection sort
3) Print the names from the sorted list
'''

#installed 'requests' with pip in this virtual environment

#STEP 1.1 import needed libraries
import requests
import math

#===============================================================
#HW 1.2 add selection_sort() to project
def selection_sort(array):
    # step 1: loop from the beginning of the array to the second to last item
    currentIndex = 0
    while (currentIndex < len(array) - 1):
        # step 2: save a copy of the currentIndex
        minIndex = currentIndex
        # step 3: loop through all indexes that proceed the currentIndex
        i = currentIndex + 1
        while (i < len(array)):
            # step 4:   if the value of the index of the current loop is less
            #           than the value of the item at minIndex, update minIndex
            #           with the new lowest value index
            if (array[i] < array[minIndex]):
                # update minIndex with the new lowest value index
                minIndex = i
            i += 1
        # step 5: if minIndex has been updated, swap the values at minIndex and currentIndex
        if (minIndex != currentIndex):
            temp = array[currentIndex]
            array[currentIndex] = array[minIndex]
            array[minIndex] = temp
        currentIndex += 1



#variable to represent url
URL_PATH = 'https://nominatim.openstreetmap.org/search'

#===============================================================
#STEP 1.2 set up skeleton code
def get_lat_lon(location):

#STEP 2.1 create PARAMS with q for query & format set to JSON
    PARAMS = {'q': location, 'format': 'json'}
#STEP 2.2 header user-agent lets the API block you if you get weird
    headers = {
        'User-Agent': 'DistanceCalc/1.0'
    }
#STEP 2.3 send a GET request & save response to a variable
#the get method is from requests module
    r = requests.get(url=URL_PATH, params=PARAMS, headers=headers)
#STEP 2.4 extract data from response object & parse JSON data
    data = r.json()
#STEP 2.5 remove comment to print data
    # print(data)
    #paste JSON text to this link for a better view of the data:
    #http://jsonviewer.stack.hu/

#STEP 3 access lat & lon values & convert to floats
    latitude = float(data[0]['lat'])
    longitude = float(data[0]['lon'])
    return [latitude, longitude]

#===============================================================
#STEP 4.1 create a new function based on a mathematical formula
#make sure math module is imported to use sin, cos, & tan
def calculate_distance(orig, dest):
#STEP 4.2 translate each commented line into code
    # dlon = lon2 - lon1
    dlon = dest[1] - orig[1]
    # dlat = lat2 - lat1
    dlat = dest[0] - orig[0]
    # a = (sin(dlat/2))^2 + cos(lat1) * cos(lat2) * (sin(dlon/2))^2
    #** denotes raising to the power of an integer
    a = (math.sin(math.radians(dlat/2))) ** 2 + \
        math.cos(math.radians(orig[0])) * \
        math.cos(math.radians(dest[0])) * \
        (math.sin(math.radians(dlon/2))) ** 2
    # c = 2 * atan2( sqrt(a), sqrt(1-a) )
    c = 2 * math.atan2(math.sqrt(a), math.sqrt(1 - a))
    R = 3961 #gives miles. switch to 6373 for kilometers
    # d = 3961 * c
    d = R * c

    return d

#===============================================================
#STEP 1.2 (continued)
def main():
    #strings in get_lat_lon() can be replaced with a street address
    # loc1 = get_lat_lon('New Mexico Museum of Natural History & Science')
    # loc2 = get_lat_lon('New Mexico Highlands University')
    # print(calculate_distance(loc1, loc2))

#STEP 5.3 make a list of tuples
    place1 = 'New Mexico Museum of Natural History & Science'
    place2 = 'New Mexico Highlands University'
#HW 1.2 (continued) add 5 more locations
    place3 = 'Brook Haven Park East'
    place4 = 'PHX Arena'
    place5 = ['1400 S Milton Rd, Flagstaff, AZ 86001', 'The Habit Burger & Grill']
    place6 = 'Pikes Peak Center'
    place7 = ['609 Gillis St, Jacksonville, FL 32212', 'Freedom Lanes Bowling & Entertainment Center']
#STEP 5.3 (continued) returns latitude & longitude from API
    loc1 = get_lat_lon(place1)
    loc2 = get_lat_lon(place2)
#HW 1.2 (continued) returns latitude & longitude from API
    loc3 = get_lat_lon(place3)
    loc4 = get_lat_lon(place4)
    loc5 = get_lat_lon(place5[0])
    loc6 = get_lat_lon(place6)
    loc7 = get_lat_lon(place7[0])
#STEP 5.1 make input nicer
#notice how to print variables within a longer string in Python using {}
    # print('{0} and {1} are {2} miles apart.'\
    #       .format(loc1, loc2, calculate_distance(loc1, loc2)))
#STEP 5.2 save the distances in a list
    dist1 = calculate_distance(loc1, loc2)
    # dist2 = calculate_distance(loc1, loc1) #placeholder line
    # distances = [dist1, dist2]
#HW 1.2 (continued) the 5 distances are calculated
    dist2 = calculate_distance(loc1, loc3)
    dist3 = calculate_distance(loc1, loc4)
    dist4 = calculate_distance(loc1, loc5)
    dist5 = calculate_distance(loc1, loc6)
    dist6 = calculate_distance(loc1, loc7)
#STEP 5.3 (continued)
    distances = [
        (dist1, place2),
    # HW 1.2 (continued) a list of tuples
        (dist2, place3),
        (dist3, place4),
        (dist4, place5[1]),
        (dist5, place6),
        (dist6, place7[1])
    ]

    print('UNSORTED LIST:')
    for obj in distances:
        print(f'{obj[1]} is ~{round(obj[0])} miles away from the museum')

    selection_sort(distances)

    print('SORTED LIST FROM CLOSEST TO FURTHEST:')
    for name in distances:
        print(name[1])

#===============================================================
if __name__ == '__main__':
    main()