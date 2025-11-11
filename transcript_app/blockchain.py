# transcript_app/blockchain.py
import hashlib
import json
from time import time

class Blockchain:
    def __init__(self):
        self.chain = []
        self.current_data = []
        # Create genesis block
        self.new_block(previous_hash="0", proof=100)

    def new_block(self, proof, previous_hash=None):
        block = {
            'index': len(self.chain) + 1,
            'timestamp': str(time()),
            'data': list(self.current_data),   # snapshot of data list
            'proof': proof,
            'previous_hash': previous_hash or (self.hash(self.chain[-1]) if self.chain else "0")
        }
        # reset current data
        self.current_data = []
        self.chain.append(block)
        return block

    def new_data(self, student, course, grade, marks):
        """Append transcript record for next block."""
        self.current_data.append({
            'student': student,
            'course': course,
            'grade': grade,
            'marks': marks
        })
        # return the index of block that will hold this data (informational)
        return (self.last_block['index'] + 1) if self.chain else 1

    @staticmethod
    def hash(block):
        # use JSON with sort_keys to ensure deterministic hashing
        block_string = json.dumps(block, sort_keys=True).encode()
        return hashlib.sha256(block_string).hexdigest()

    @property
    def last_block(self):
        return self.chain[-1]

    def proof_of_work(self, last_proof):
        proof = 0
        while not self.valid_proof(last_proof, proof):
            proof += 1
        return proof

    @staticmethod
    def valid_proof(last_proof, proof):
        guess = f'{last_proof}{proof}'.encode()
        guess_hash = hashlib.sha256(guess).hexdigest()
        return guess_hash[:4] == "0000"

    def is_chain_valid(self):
        """Return True if chain is valid, False if tampered."""
        for i in range(1, len(self.chain)):
            current = self.chain[i]
            previous = self.chain[i - 1]

            # check previous hash matches
            if current['previous_hash'] != self.hash(previous):
                return False

            # check proof
            if not self.valid_proof(previous['proof'], current['proof']):
                return False

        return True
