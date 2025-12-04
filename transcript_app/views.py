from django.shortcuts import render, redirect, get_object_or_404
from django.http import HttpResponse
from django.utils import timezone
from .models import Student, Course, Transcript
from .forms import TranscriptForm
import hashlib
import json


# 🧱 Simple Blockchain class
class Block:
    def __init__(self, index, data, previous_hash):
        self.index = index
        self.timestamp = str(timezone.now())
        self.data = data
        self.previous_hash = previous_hash
        self.hash = self.calculate_hash()

    def calculate_hash(self):
        block_string = json.dumps({
            "index": self.index,
            "timestamp": self.timestamp,
            "data": self.data,
            "previous_hash": self.previous_hash
        }, sort_keys=True).encode()
        return hashlib.sha256(block_string).hexdigest()


# 🧩 Create Blockchain
class Blockchain:
    def __init__(self):
        self.chain = [self.create_genesis_block()]

    def create_genesis_block(self):
        return Block(0, "Genesis Block", "0")

    def get_latest_block(self):
        return self.chain[-1]

    def add_block(self, data):
        new_block = Block(len(self.chain), data, self.get_latest_block().hash)
        self.chain.append(new_block)

    def is_chain_valid(self):
        for i in range(1, len(self.chain)):
            curr = self.chain[i]
            prev = self.chain[i - 1]
            if curr.hash != curr.calculate_hash():
                return False
            if curr.previous_hash != prev.hash:
                return False
        return True


# 🔹 Initialize blockchain
blockchain = Blockchain()


# -------------------- VIEWS --------------------

def transcript_list(request):
    transcripts = Transcript.objects.all()
    return render(request, 'transcript_app/transcript_list.html', {'transcripts': transcripts})


def add_transcript(request):
    if request.method == "POST":
        form = TranscriptForm(request.POST)
        if form.is_valid():
            transcript = form.save()
            blockchain.add_block({
                "student": transcript.student.name,
                "course": transcript.course.name if transcript.course else "N/A",
                "grade": transcript.grade,
                "marks": transcript.marks,
                "time": str(transcript.submitted_at)
            })
            return redirect('transcript_list')
    else:
        form = TranscriptForm()
    return render(request, 'transcript_app/add_transcript.html', {'form': form})


def edit_transcript(request, pk):
    transcript = get_object_or_404(Transcript, pk=pk)
    if request.method == "POST":
        form = TranscriptForm(request.POST, instance=transcript)
        if form.is_valid():
            form.save()
            return redirect('transcript_list')
    else:
        form = TranscriptForm(instance=transcript)
    return render(request, 'transcript_app/edit_transcript.html', {'form': form})


def delete_transcript(request, pk):
    transcript = get_object_or_404(Transcript, pk=pk)
    transcript.delete()
    return redirect('transcript_list')


#def dashboard(request):
  #  return render(request, 'transcript_app/dashboard.html')

def dashboard(request):
    total_students = Student.objects.count()
    total_courses = Course.objects.count()
    total_transcripts = Transcript.objects.count()
    context = {
        "total_students": total_students,
        "total_courses": total_courses,
        "total_transcripts": total_transcripts,
    }
    return render(request, 'transcript_app/dashboard.html', context)

# -------------------- BLOCKCHAIN VIEWS --------------------

def blockchain_view(request):
    return render(request, 'transcript_app/blockchain.html', {'chain': blockchain.chain})


# verify blockchain
def verify_chain(request):
    is_valid = blockchain.is_chain_valid()
    context = {
        "is_valid": is_valid,
        "chain": blockchain.chain
    }
    return render(request, "transcript_app/verify_chain.html", context)



def blockchain_records(request):
    return render(request, 'transcript_app/blockchain_records.html', {'chain': blockchain.chain})
