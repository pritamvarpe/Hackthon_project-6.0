from django.shortcuts import render, redirect
from django.contrib import messages
from django.http import JsonResponse
from .forms import FarmInputForm
from .models import FarmInput, Recommendation
from .ml_model import yield_predictor
import traceback

def home(request):
    """Home page view"""
    return render(request, 'advisory/home.html')

def farm_input(request):
    """Farm input form view"""
    if request.method == 'POST':
        form = FarmInputForm(request.POST)
        if form.is_valid():
            try:
                farm_input_obj = form.save()
                
                # Generate ML prediction
                predicted_yield, confidence = yield_predictor.predict_yield(farm_input_obj)
                recommendations = yield_predictor.generate_recommendations(farm_input_obj, predicted_yield)
                
                # Ensure all required fields are present
                if not all(key in recommendations for key in ['action_1', 'action_2', 'action_3', 'reasoning', 'estimated_gain']):
                    raise ValueError("Incomplete recommendation data generated")
                
                # Save recommendation
                recommendation = Recommendation.objects.create(
                    farm_input=farm_input_obj,
                    predicted_yield=float(predicted_yield),
                    confidence_interval=str(confidence),
                    estimated_gain=float(recommendations['estimated_gain']),
                    action_1=str(recommendations['action_1']),
                    action_2=str(recommendations['action_2']),
                    action_3=str(recommendations['action_3']),
                    reasoning=str(recommendations['reasoning'])
                )
                
                messages.success(request, "AI recommendation generated successfully!")
                return redirect('recommendation', recommendation_id=recommendation.id)
                
            except Exception as e:
                messages.error(request, f"Error generating recommendation: {str(e)}. Please try again.")
                print(f"Error in farm_input view: {e}")  # For debugging
        else:
            messages.error(request, "Please correct the errors in the form.")
                
    else:
        form = FarmInputForm()
    
    return render(request, 'advisory/farm_input.html', {'form': form})

def recommendation(request, recommendation_id):
    """Display recommendation results"""
    try:
        recommendation = Recommendation.objects.get(id=recommendation_id)
        
        # Get district average for comparison
        farm_input = recommendation.farm_input
        district_avg = yield_predictor.get_district_average(farm_input.district, farm_input.crop, farm_input.season)
        
        # Calculate total production
        total_production = recommendation.predicted_yield * farm_input.field_area
        
        # Calculate improvement percentage
        improvement = 0
        if district_avg > 0:
            improvement = ((recommendation.predicted_yield - district_avg) / district_avg) * 100
        
        context = {
            'recommendation': recommendation,
            'total_production': total_production,
            'yield_comparison': {
                'predicted': recommendation.predicted_yield,
                'district_avg': district_avg,
                'improvement': improvement
            }
        }
        
        return render(request, 'advisory/recommendation.html', context)
    except Recommendation.DoesNotExist:
        messages.error(request, "Recommendation not found. Please try generating a new recommendation.")
        return redirect('farm_input')
    except Exception as e:
        messages.error(request, f"Error loading recommendation: {str(e)}")
        return redirect('farm_input')

def about(request):
    """About page view"""
    return render(request, 'advisory/about.html')