global str, char_binary_mapping
str  = "ABACABADCCCCCCDDDDDEBBEEAAAABBAAEE"
char_binary_mapping = {}

class Huffmancode:
    def __init__(self, freq, data , left ,right):
        self.freq = freq
        self.data = data
        self.left = left
        self.right = right
        

def generate_tree(mapping):
    """
    Get keysets from mapping dict

    For each keyset char , generate a node

    priorityQ ==> array to store all these nodes
    """

    keyset = mapping.keys() # used to get keys
    priorityQ=[]
    for c in keyset:
        node = Huffmancode(mapping[c], c , None , None)
        priorityQ.append(node)
        #sort priorityQ based on freq
        priorityQ = sorted(priorityQ , key = lambda x : x.freq) # -----*****----- imp line 

    while len(priorityQ)>1 :
        first = priorityQ.pop(0)
        second = priorityQ.pop(0)
        #merge nodes
        merge_node  = Huffmancode(first.freq + second.freq , '-' , first , second)

        priorityQ.append(merge_node)
        priorityQ = sorted(priorityQ , key = lambda x: x.freq)
    
    return priorityQ.pop(0)

def set_binary_code(node, str):
    """
    Generates dictionary of character and binary codes

    Recursively searches left and right nodes
    """
    if node is not None:

        if node.left is None and node.right is None:
            char_binary_mapping[node.data] = str

        #left
        str +='0'
        set_binary_code(node.left , str)
        str = str[:-1]

        #right
        str += '1'
        set_binary_code(node.right , str)
        str = str[:-1]


def encoding(str):
    #dict (character , freq)
    mapping = {}

    # go through each character in str
    for c in str:
        
        #for each character check if its present in mapping dict 
        if c not in mapping:
            mapping[c] = 1
        else:
            mapping[c] += 1
    
    #generate tree from mapping
    root = generate_tree(mapping)

    #generate binary code mapping
    set_binary_code(root , '')

    print("\n")
    print(" char | huffman code")
    for char in mapping:
        print(' %-4r | %12s ' % (char , char_binary_mapping[char]))

    print("\n")
    s = ''
    for c in str:
        s += char_binary_mapping[c]
    return s

print(encoding(str))

print("\n")

"""
Time complexity : O(n + k^2 log k)
Space complexity : O (n + k)
"""