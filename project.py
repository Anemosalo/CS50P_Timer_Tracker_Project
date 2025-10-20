
import os
from sys import exit
import time
from datetime import datetime
import csv
from matplotlib import pyplot as plt

def main():
    while True:
        clear()
        print("\n✨ Welcome to the Focus App - your own personal time tracker ✨\n")
        print(f" 1) Start Study Session\n 2) View Stats\n 3) View Graph\n 4) Exit")
        try:
            choice = int(input(""))
        except:
            exit("  Invalid Input ):")
        if choice not in range(5):
            exit("  Invalid Choice Number ): ")


        if choice == 1:
            start_sess()
        elif choice == 2:
            stats()
        elif choice == 3:
            graph()
        else:
            clear()
            exit("         \n    👋 GoodBye 👋\n\n")




def start_sess():
    clear()
    c = input("Input Activity Name: ").strip().lower()
    t = input("Input Time (5m or 1h or 1h 5m eg.): ").strip().lower()
    c = c.lower()
    t = t.lower()
    total_m = calc_m(t)

    total=0
    total_s = total_m * 60
    try:

        for i in range(total_s, 0 , -1):
            mins,secs=divmod(i,60)
            print(f"\r {mins:02d}:{secs:02d}",end="")
            total +=1/60
            time.sleep(1)
        print("\n###############")
        print("end of time")
        print("###############")
        logger(c,total_m)
    except KeyboardInterrupt:
        total_m = round(total)
        print("\n###############")
        print("Early Session End")
        print("###############")
    logger(c,total_m)

def logger(category,minutes):
    curr = datetime.now()
    date = curr.strftime("%Y-%m-%d")
    time_str = curr.strftime("%H:%M")
    with open("database.csv", "a", newline="")as file:
        wr = csv.writer(file)
        wr.writerow([date,time_str,category,minutes])
        print(f"{minutes} minutes added to {category}")



def clear():
    os.system("cls" if os.name == "nt" else "clear")



def stats():
    clear()
    try:
        with open("database.csv") as file:
            r = csv.reader(file)
            data = list(r)
    except FileNotFoundError:
        print("No Sessions Found")
        return
    dateSort={}
    catSort={}
    dateSort, catSort = data_cruncher(data)
    print("\r##############################")
    print("       ⚙⚙⚙  Results  ⚙⚙⚙")
    print("##############################\n\n")
    print("######################")
    print("Sorted by time⌛: ")
    print("######################\n")
    for date in sorted(dateSort.keys()):
        print(f"{date} - {dateSort[date]} minutes tracked.")
    print("\n######################")
    print("Sorted by category🔗: ")
    print("######################\n")
    i = 1
    sorted_cat = sort(catSort)
    print(f"")
    while True:
        for cat,total in sorted_cat:
            print(f"{i}) {cat} - {total} minutes")
            i+=1
        rem = input(f"\nRemove Category? Y/N: ").lower().strip()
        if rem == "y":
            i=1
            try:
                index = int(input(f"Chose category to remove (1 to {i-1}): "))
                if index>i-1 or index <1:
                    continue
                cat_to_rm = list(sorted(catSort.items(),key = lambda x:x[1]))[index-1][0]
                confirm = input(f"Are you sure you want to delete all data for {cat_to_rm}? (Y/N): " ).lower().strip()
                if confirm !="y":
                    print("Cancelled")
                    continue
                new_data = [row for row in data if row[2] != cat_to_rm]
                with open ("database.csv","w",newline="") as file:
                    wr = csv.writer(file)
                    wr.writerows(new_data)
                print(f"Category {cat_to_rm} removed ✅")

            except:
                print("Invalid number")
        else:
            break
    anwser = input("Continue Y/N: ").lower().strip()
    if anwser != "y":
        clear()
        exit("          \n    👋 GoodBye 👋\n\n")

def sort(dictCat):
    sortedCat = sorted(dictCat.items(), key = lambda x:x[1])
    return sortedCat


def data_cruncher(data):
    dateSort= {}
    catSort = {}
    for row in data:
        date ,time,category, minutes = row
        minutes = int(minutes)
        dateSort[date] = dateSort.get(date,0)+ minutes
        catSort[category] = catSort.get(category,0)+ minutes
    return dateSort, catSort




def graph():
    clear()
    try:
        with open("database.csv") as file:
            r = csv.reader(file)
            data = list(r)
    except FileNotFoundError:
        print("No Sessions found")
        return
    catSort={}
    for row in data:
        if len(row)!=4:
            continue
        date,time_str,category,minutes = row
        try:
            minutes = int(minutes)
        except ValueError:
            continue
        catSort[category] = catSort.get(category,0)+minutes
    if not catSort:
        print("No data to plot")
        return 0
    categories=[]
    total = []
    sorted_data = sorted(catSort.items(), key = lambda x : x[1])
    for item in sorted_data:
        categories.append( item[0])
        total.append( item[1])
    plt.bar(categories,total)
    plt.title("Time Per Category")
    plt.ylabel("Minutes")
    plt.xlabel("Category")
    plt.tight_layout()
    try:
        plt.savefig("graph.png")
        print("Graph Saved as graph.png")
        anwser = input("Continue? Y/N: ").lower().strip()

    except:
        print("Error while trying to save graph")
    if anwser !="y":
        clear()
        exit("          \n    👋 GoodBye 👋\n\n")





def calc_m(time):

    time_split = time.split(" ")
    total_m = 0
    for s in time_split:
        s = s.lower()
        if s.endswith("h"):
            total_m += int(s[:-1]) *60
        elif s.endswith("m"):
            total_m += int(s[:-1])
        else:
            raise ValueError

    return total_m







if __name__ == "__main__":

    main()

