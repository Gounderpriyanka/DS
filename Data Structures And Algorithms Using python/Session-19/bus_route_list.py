# Task 1.Write 'bus_route_list.py' in a folder named 'bus_route_list' with a class `Node` holding
#  `stop_name` and `next` (starting as None) and a class `BusRoute` with `head` set to None and
#  a method `add_stop(stop_name)` that adds a new node at the end by walking to the last node.
#  Add 5 Ahmedabad stops of your choice, then print the head's stop name and the name of the stop after it.


'''l1 = ["Maninagar","Kalupur","Lal Darwaja","Paldi","Nehrunagar"]

class node:
    def __init__(self,data):
        self.data = data
        self.next = None

class Busroute:
    def __init__(self):
        self.head = None

    def add_stop(self,stop_name):
        new_node = node(stop_name)

        if self.head == None:
            self.head = new_node
        else:
            temp = self.head

            while temp.next:
                temp = temp.next
            temp.next = new_node

route = Busroute()
route.add_stop("maninager")
route.add_stop("Kalpur")
route.add_stop("Lal darwaja")

print("First route:",route.head.data)

print("Second route:",route.head.next.data)'''

#2.Add `display_route()` to `BusRoute` that prints the stops as 'A -> B -> C -> END' by traversing from the
#  head, and `count_stops()` that returns the number of nodes. For an empty route, print 'No stops yet'
#  and return 0. Test on an empty route and on your 5-stop route.



class node:
    def __init__(self,data):
        self.data = data
        self.next = None

class busroute:
    def __init__(self):
        self.head = None
        

    def add_stops(self,stop_name):
        new_node = node(stop_name)

        if self.head == None:
            self.head = new_node
        else:
            current = self.head

            while current.next:
                current = current.next
            current.next = new_node

    def display_route(self):
        if self.head is None:
            print("No stop !")
            return
        current = self.head
        while current:
            print(current.stop_name, end=" -> ")
            current = current.next
        print("End")
    def
obj1 = busroute()
obj1.add_stops("a")
obj1.add_stops("b")
obj1.add_stops("c")
obj1.add_stops("d")




        
        