from hashlib import sha256

def updatehash(*args):
    hash_text =""; h = sha256()
    for arg in args:
        hash_text += str(arg)
    h.update(hash_text.encode('utf-8'))
    return h.hexdigest()

print(updatehash("Working", "hello"))
class Block():
    data = None
    nonce = 0
    hash = None
    previous_hash = "0"*64
    def __init__(self, data, number):
        self.data = data
        self.number = number
    def hash(self):
        return updatehash(
            self.data, 
            self.nonce, 
            self.hash, 
            self.previous_hash)
    
    def __str__(self):
        return str("Block#: %s \n Hash: %s \n Previous: %s \n Data: %s \n Nonce: %s \n" %(self.number, self.hash, self.previous_hash, self.data, self.nonce))

class Blockchain():
    difficulty  = 4
    def __init__(self, chain=[]):
        self.chain = chain

    def add(self, block):
        self.chain.append(
            {'hash': block.hash, 
             'previous_hash': block.previous_hash, 
             'data': block.data, 
             'nonce': block.nonce,})

def main():
    pass

if __name__ == "__main__":
    Block = Block("Init Block", 1)
    print(Block)