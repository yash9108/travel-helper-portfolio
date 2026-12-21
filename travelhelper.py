#!/usr/bin/env python3

import sys
import os
def readfile(file):
    if not os.path.exists(file) or not os.path.isfile(file) or not os.access(file, os.R_OK):
        print("Error: File does not exist or is not readable")
        return None

    lines = []
    f = open(file, "r")
    for line in f:
        line = line.strip()
        if line != "":
            lines.append(line)
    f.close()
    return lines

def showroutes(lines):
    if len(lines) == 0:
        print("No distance information in this file")
        return

    print("Origin-destination cities:")
    for line in lines:
        parts = line.split(",")
        city1 = parts[0]
        city2 = parts[1]
        print(city1 + "-" + city2)

def showfrom(lines, city):
    found = False
    for line in lines:
        city1, city2, km = line.split(",")
        if city1 == city:
            if not found:
                print("Destinations from " + city + ":")
                found = True
            print("City: " + city2)
            print("Distance: " + km)
    if not found:
        print("No known destinations from " + city)

def showshort(lines, maxkm):
    found = False
    for line in lines:
        city1, city2, km = line.split(",")
        if int(km) <= maxkm:
            if not found:
                print("Cities within " + str(maxkm) + " Km distance:")
                found = True
            print(city1 + "-" + city2)
            print("Distance: " + km)
    if not found:
        print("No cities within " + str(maxkm) + " Km")

def myinfo():
    print("Travel Helper - portfolio copy")

def run():
    args = sys.argv

    if len(args) < 3:
        print("Invalid command syntax")
        return

    cmd = args[1]
    file = args[-1]

    if cmd not in ["-a", "-o", "-d", "-v"]:
        print("Invalid command syntax")
        return

    if cmd == "-v":
        myinfo()
        return

    data = readfile(file)
    if data is None:
        return

    if cmd == "-a":
        showroutes(data)

    elif cmd == "-o":
        if len(args) != 4:
            print("Invalid command syntax")
            return
        city = args[2]
        showfrom(data, city)

    elif cmd == "-d":
        if len(args) != 4:
            print("Invalid command syntax")
            return
        try:
            km = int(args[2])
        except:
            print("Invalid distance argument")
            return
        showshort(data, km)
        
if __name__ == "__main__":
    run()