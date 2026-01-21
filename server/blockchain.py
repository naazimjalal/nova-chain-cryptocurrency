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
    def calc_hash(self):
        return updatehash(
            self.data, 
            self.nonce, 
            self.previous_hash)
    
    def __str__(self):
        return str("Block#: %s \n Hash: %s \n Previous: %s \n Data: %s \n Nonce: %s \n" %(self.number, self.hash, self.previous_hash, self.data, self.nonce))

class Blockchain():
    difficulty  = 3
    def __init__(self, chain=[]):
        self.chain = chain

    def add(self, block):
        self.chain.append(block)
    def mine(self, block):
        try:
            block.previous_hash = self.chain[-1].calc_hash()
        except IndexError:
            pass
        while True:
            block.hash = block.calc_hash()
            if block.hash[:self.difficulty]=="0"*self.difficulty:
                self.add(block)
                break
            else:
                block.nonce +=1
    def isValid(self):
        for i in range(1, len(self.chain)):
            _previous = self.chain[i].previous_hash
            _current = self.chain[i].hash()
            if _previous != _current or _current[:self.difficulty]!="0"*self.difficulty:
                return False
        return True
def main():
    pass

if __name__ == "__main__":
    blockchain = Blockchain()
    datab = ["Hello", "World", "This", "Is"]
    num =0
    for data in datab:
        num+=1
        blockchain.mine(Block(data, num))
    for block in blockchain.chain:
        print(block)