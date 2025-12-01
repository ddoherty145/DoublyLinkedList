from Node import Node

class DoublyLinkedList:
  
  def __init__(self):
    self.head = None
    self.tail = None

  def append(self, new_data):
    if self.head is None:
      new_node = Node(new_data)
      self.head = new_node
      self.tail = new_node
    else:
      new_node = Node(new_data)
      new_node.previous = self.tail
      self.tail.next = new_node
      self.tail = new_node

  def insert(self, item, index):
    new_node = Node(item)
    
    # Case 1: Insert at head (index 0)
    if index == 0:
      if self.head is None:
        self.head = new_node
        self.tail = new_node
      else:
        new_node.next = self.head
        self.head.previous = new_node
        self.head = new_node
      return

    # Traverse to node *before* insertion point
    current_node = self.head
    for i in range(index - 1):
      if current_node is None:
        raise IndexError("Index out of bounds")
      current_node = current_node.next
      
    if current_node is None:
        raise IndexError("Index out of bounds")

    # Case 2: Insert at tail (if current_node is the tail)
    if current_node == self.tail:
      self.tail.next = new_node
      new_node.previous = self.tail
      self.tail = new_node
    
    # Case 3: Insert in the middle
    else:
      next_node = current_node.next 

      new_node.previous = current_node
      current_node.next = new_node

      new_node.next = next_node
      next_node.previous = new_node

  def remove(self, value):
    current_node = self.head
    
    while current_node is not None:
      if current_node.data == value:
        
        # Case A: Removing the head
        if current_node == self.head:
          self.head = current_node.next
          if self.head is not None:
            self.head.previous = None
          else:
            self.tail = None
            
        # Case B: Removing the tail
        elif current_node == self.tail:
          self.tail = current_node.previous
          if self.tail is not None:
            self.tail.next = None
            
        # Case C: Removing a middle node
        else:
          prev_node = current_node.previous
          next_node = current_node.next
          
          prev_node.next = next_node
          next_node.previous = prev_node
          
        current_node.previous = None
        current_node.next = None
        return True
        
      current_node = current_node.next
      
    return False

  def update(self, item, value):
    node_to_update = self.find_node(item)
    
    if node_to_update is not None:
      node_to_update.data = value
      return True
    return False

  def find(self, item):
    return self.find_node(item) is not None

  def find_node(self, item):
    current_node = self.head
    while current_node is not None:
      if current_node.data == item:
        return current_node
      current_node = current_node.next
    return None

  # Optional helper for printing the list forward
  def __str__(self):
      nodes = []
      current = self.head
      while current:
          nodes.append(str(current.data))
          current = current.next
      return " <-> ".join(nodes)