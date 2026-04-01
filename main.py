def calculate_total(data):
    if not data:
        return 0
    return sum(data)
def calculate_average(data):
    if not data:
        return 0
    return sum(data)/len(data)
def findMax(data):
    if not data:
        return None
    return max(data)
def findMin(data):
    if not data:
        return None
    return min(data)
def top_values(data):
    if not data:
        return []
    sorteddata= sorted(data, reverse=True)
    return sorteddata[:3]
def display_topvalues(data):
    topValues= top_values(data)
    if not topValues:
        print("No data available")
        return
    print("\n Top 3 Sales")
    print("--------------------")
    for i, value in enumerate(topValues, start=1):
        print(f"{i}. {value}")

def display_info(data):
    
    total= calculate_total(data)
    average= calculate_average(data)
    min= findMin(data)
    max= findMax(data)
    print("\n  Sales Report")
    print("-----------------------")
    print("Total Sales: ", total)
    print("Average Sales: ", average)
    print("Highest Sales: ", max)
    print("Lowest Sales: ", min)
   
def load_data(filename):
    data=[]
    with open(filename, 'r') as file:
        next(file)
        for line in file:
            parts= line.strip().split(",")
            amounts=int(parts[1])
            data.append(amounts)
    return data
