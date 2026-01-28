class listnode:
    def __init__(self,val):
        self.val=val
        self.next=None

def iscycle(head):
    slow=head
    fast=head
    while fast and fast.next:
        slow=slow.next
        fast=fast.next.next

        if slow==fast:
            return True
        
    return False

# 1 → 2 → 3 → 4 → 2 
head = listnode(1)
head.next = listnode(2)
head.next.next = listnode(3)
head.next.next.next = listnode(4)
head.next.next.next.next = head.next  

print(iscycle(head)) 


