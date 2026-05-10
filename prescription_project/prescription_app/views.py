from django.shortcuts import render, redirect
from .models import Prescription
from .forms import PrescriptionForm


# 🔥 Drug Interaction Logic
def check_interactions(medicine_list):
    interactions = [
        # 🔴 HIGH RISK
        ("warfarin", "aspirin", "HIGH"),
        ("warfarin", "ibuprofen", "HIGH"),
        ("clarithromycin", "simvastatin", "HIGH"),
        ("amoxicillin", "methotrexate", "HIGH"),
        ("lisinopril", "potassium", "HIGH"),
        ("digoxin", "verapamil", "HIGH"),
        ("nitrate", "sildenafil", "HIGH"),

        # 🟠 MEDIUM RISK
        ("metformin", "alcohol", "MEDIUM"),
        ("prednisone", "ibuprofen", "MEDIUM"),
        ("albuterol", "caffeine", "MEDIUM"),
        ("sertraline", "ibuprofen", "MEDIUM"),
        ("omeprazole", "clopidogrel", "MEDIUM"),

        # 🟡 LOW RISK
        ("paracetamol", "caffeine", "LOW"),
        ("cetirizine", "melatonin", "LOW"),
        ("vitamin d3", "calcium", "LOW"),
    ]

    meds = [m.strip().lower().split()[0] for m in medicine_list]

    warnings = []

    for a, b, level in interactions:
        if a in meds and b in meds:
            warnings.append({
                "pair": f"{a} + {b}",
                "level": level
            })

    return warnings


# 📋 List all prescriptions
def prescription_list(request):
    prescriptions = Prescription.objects.all().order_by('-created_at')
    return render(request, 'prescription/list.html', {'prescriptions': prescriptions})


# ➕ Add prescription
def add_prescription(request):
    warnings = []

    if request.method == 'POST':
        form = PrescriptionForm(request.POST)
        if form.is_valid():

            patient = form.cleaned_data['patient_name']
            new_meds = form.cleaned_data['medicines'].split(',')

            # 🔥 Get old prescriptions of same patient
            previous_prescriptions = Prescription.objects.filter(patient_name=patient)

            old_meds = []
            for p in previous_prescriptions:
                old_meds.extend(p.medicines.split(','))

            # 🔥 Combine ALL medicines
            all_meds = old_meds + new_meds

            # Normalize
            all_meds = [m.strip().lower().split()[0] for m in all_meds]

            # 🔥 Check interactions across all
            warnings = check_interactions(all_meds)

            prescription = form.save()

            return render(request, 'prescription/result.html', {
                'prescription': prescription,
                'warnings': warnings
            })

    else:
        form = PrescriptionForm()

    return render(request, 'prescription/add.html', {'form': form})

from django.shortcuts import get_object_or_404

from django.shortcuts import render, get_object_or_404
from .models import Prescription
from .utils import check_interactions   # ✅ make sure this import exists

def patient_detail(request, id):
    p = get_object_or_404(Prescription, id=id)

    # ✅ Split medicines into list
    meds = [m.strip() for m in p.medicines.split(',')]

    # ✅ Get interaction warnings
    warnings = check_interactions(meds)

    return render(request, 'prescription/patient_detail.html', {
        'p': p,
        'warnings': warnings
    })