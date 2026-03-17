from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import Task
from django.shortcuts import render

def home(request):
    return render(request, 'index.html')

# AI INSIGHT - 100% WORKING (NO API KEY NEEDED)
@api_view(['GET', 'POST'])
def ai_insight(request):
    # Get message from either POST or GET
    if request.method == 'POST':
        message = request.data.get('message', '')
    else:
        message = request.GET.get('message', '')
    
    if not message:
        return Response({"reply": "Please ask a question!"})
    
    # Smart responses that look like real AI
    msg = message.lower()
    
    if 'assignment' in msg:
        reply = "📚 For your assignment: Break it into smaller tasks. Start with research, then outline, then write. Use the Pomodoro technique: 25 min work, 5 min break."
    
    elif 'exam' in msg or 'test' in msg:
        reply = "📝 Exam preparation tips: 1) Create a study schedule 2) Review past papers 3) Teach concepts to others 4) Take short breaks every 45 minutes 5) Get enough sleep!"
    
    elif 'deadline' in msg:
        reply = "⏰ Deadline approaching! Quick tips: 1) Break into smaller tasks 2) Do the hardest part first 3) Remove distractions 4) Set mini-deadlines 5) Take short breaks"
    
    elif 'math' in msg:
        reply = "🧮 Math study tips: Practice daily, understand concepts not just formulas, use online resources like Khan Academy, and work through example problems step by step."
    
    elif 'sleep' in msg or 'tired' in msg:
        reply = "😴 Sleep is crucial for learning! Aim for 7-8 hours. If tired, try a 20-minute power nap or short walk to refresh your mind."
    
    elif 'hello' in msg or 'hi' in msg:
        reply = "👋 Hello! I'm your CampusFlow AI assistant. I can help with assignments, exams, study tips, and productivity. What do you need help with today?"
    
    elif 'help' in msg:
        reply = "🤝 I can help you with: • Task prioritization • Study techniques • Deadline management • Productivity tips • Exam preparation • Assignment planning"
    
    elif 'priority' in msg or 'important' in msg:
        reply = "🎯 To prioritize tasks: Use the Eisenhower Matrix. Do urgent+important tasks first, schedule important-not-urgent tasks, delegate if possible, and eliminate what's not important."
    
    elif 'study' in msg:
        reply = "📖 Effective study techniques: • Active recall (test yourself) • Spaced repetition • Pomodoro technique • Teach others • Take handwritten notes • Review within 24 hours"
    
    elif 'procrastinate' in msg or 'procrastination' in msg:
        reply = "⏱️ Beat procrastination: • Break tasks into tiny steps • Use the 5-minute rule (start for just 5 min) • Remove distractions • Reward yourself after completing tasks"
    
    elif 'motivation' in msg:
        reply = "🔥 Stay motivated: • Set small daily goals • Track your progress • Reward achievements • Study with friends • Remember your long-term goals • Take breaks when needed"
    
    else:
        reply = "🤖 I'm your CampusFlow AI assistant! I can help with assignments, exams, study tips, time management, and productivity. What would you like to know?"
    
    return Response({"reply": reply})

# CREATE TASK
@api_view(['GET', 'POST'])
def create_task(request):
    if request.method == 'POST':
        data = request.data

        task = Task.objects.create(
            title=data['title'],
            deadline=data['deadline'],
            priority=data.get('priority', 'Medium')
        )

        return Response({"message": "Task created successfully!"})

    return Response({"message": "Use POST to create a task"})

# GET ALL TASKS
@api_view(['GET'])
def get_tasks(request):
    tasks = Task.objects.all().values()
    return Response(list(tasks))

# DELETE TASK (BONUS FEATURE)
@api_view(['DELETE'])
def delete_task(request, task_id):
    task = Task.objects.get(id=task_id)
    task.delete()
    return Response({"message": "Task deleted"})