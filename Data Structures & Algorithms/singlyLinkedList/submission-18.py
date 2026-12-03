class ListNode:
    def __init__(self, val = 0):
        self.val = val
        self.next = None

class LinkedList:
    def __init__(self):
        self.head = self.tail = ListNode(0)
    
    # get ith node. return -1 if out of bounds
    def get(self, index: int) -> int:
        # set i = 0 and curr = self.head.next
        # while progress is being made
        #   if i == index, return curr.val
        #   increment i and move to next node
        # return -1 
        i = 0
        curr = self.head.next
        while curr:
            if i == index:
                return curr.val
            i += 1
            curr = curr.next
        return -1 
        
    # insert node at front of list
    def insertHead(self, val: int) -> None:
        # create new_node
        # new_node.next to head.next
        # point head.next to new_node
        # if node new_node.next (empty before insertion): update tail pointer

        new_node = ListNode(val)
        new_node.next = self.head.next
        self.head.next = new_node
        
        if not new_node.next:
            self.tail = new_node

    # insert node at end of list
    def insertTail(self, val: int) -> None:
        # create new_node
        # point tail to new_node
        # update tail pointer to new_node
        new_node = ListNode(val)
        self.tail.next = new_node
        self.tail = new_node

    # remove ith node. return false if out of bounds
    def remove(self, index: int) -> bool:
        # instantiate i to 0 and curr = self.head
        # while i < index and curr:
        #   move onto next node
        #   increment i
        # if current node and next node exist:
        #   IF curr.next IS the tail, then update tail to be curr
        #   point curr to curr.next.next (node after target)
        #   return True 
        # return False
        i = 0
        curr = self.head
        while i < index and curr:
            curr = curr.next
            i += 1
        if curr and curr.next:
            if curr.next == self.tail:
                self.tail = curr
            curr.next = curr.next.next
            return True
        return False
        
    # return list of values
    def getValues(self) -> List[int]:
        # create empty values list
        # while `curr` node exists
        #   push value to values
        # return values 

        values = []
        curr = self.head.next

        while curr:
            values.append(curr.val)
            curr = curr.next

        return values

test_list = LinkedList()
test_list.insertHead(1)
test_list.insertHead(0)
test_list.insertHead(2)
test_list.insertTail(2)
test_list.insertTail(3)
test_list.remove(0)
print(test_list.tail.val)
print(test_list.getValues())