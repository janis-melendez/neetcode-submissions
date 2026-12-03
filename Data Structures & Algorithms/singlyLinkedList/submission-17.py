class ListNode:
    def __init__(self, val = 0, next = None):
        self.val = val
        self.next = next

class LinkedList:
    # Initialize an empty list
    def __init__(self):
        # create head and tail to dummy node
        self.head = self.tail = ListNode(0)

    # return the value of the ith node. -1 if out of bounds.
    def get(self, index: int) -> int:
        # while progress is being made and i <= index
        #   move to next node and increase i
        # return curr.val if curr exists else return -1

        i = 0
        curr = self.head.next

        while curr and i < index:
            curr = curr.next
            i += 1
            
        return curr.val if curr else -1
        
    # insert at the head of list
    def insertHead(self, val: int) -> None:
        # create new node
        # point new node to head.next
        # point dummy head node to new node
        # increase length
        # if tail does not exist, set tail pointer to new_node

        new_node = ListNode(val)
        new_node.next = self.head.next
        self.head.next = new_node

        if not new_node.next:
            self.tail = new_node
        
    # insert at tail of list
    def insertTail(self, val: int) -> None:
        # create new node
        # point tail to new node
        # update tail pointer
        new_node = ListNode(val)
        self.tail.next = new_node
        self.tail = new_node
        
    # remove ith node. Return false if out of bounds, else true
    def remove(self, index: int) -> bool:
        # set curr to head.next
        # while curr exists and i < index:
        #   move to next node and increment i
        # if curr and curr.next exists; 
        #   update tail if next element IS the tail
        #   point curr.next to node after target and return True
        # return False

        i = 0
        curr = self.head

        while curr and i < index:    
            curr = curr.next
            i += 1

        if curr and curr.next:
            if curr.next == self.tail:
                self.tail = curr
            curr.next = curr.next.next
            return True
            
        return False
        
    # return array of all values
    def getValues(self) -> List[int]:
        # starting on head, walk to end of list; push elements into return array
        values = []
        curr = self.head.next

        while curr:
            values.append(curr.val)
            curr = curr.next
        
        return values