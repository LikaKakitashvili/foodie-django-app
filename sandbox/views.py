from django.shortcuts import redirect, render
from django.views.generic import DetailView
from recipes.models import Recipe
from sandbox.forms import FeedbackForm
from sandbox.models import Feedback

# Create your views here.

def feedback_view(request):
    request.session['feedback_visits']=request.session.get('feedback_visits', 0)+1
    if request.method=="POST":
        form=FeedbackForm(request.POST)
        if form.is_valid():
            request.session['feedback_data']= form.cleaned_data
            return redirect("sandbox:feedback_review")
    else:
        form=FeedbackForm()
    context={"form": form,
             'visits': request.session['feedback_visits']}
    
    return render(request, "sandbox/feedback_form.html", context)

def feedback_review(request):
      feedback_data=request.session.get("feedback_data", {})
      if request.method=="POST":
          Feedback.objects.create(**feedback_data)
          del request.session['feedback_data']
          return redirect("foodie_app:index")
      form=FeedbackForm(initial=feedback_data)
      return render(request, "sandbox/feedback_review.html", {'form': form})


# Removed unused view: thanks_view