from django.shortcuts import render, redirect, get_object_or_404
from django.http import HttpResponse
from django.template.loader import render_to_string
from weasyprint import HTML
from .models import CV, Education, Experience


# ── Home Page ──
def home(request):
    return render(request, 'cv_app/home.html')


# ── CV Create ──
def create_cv(request):
    if request.method == 'POST':
        # CV বানাও
        cv = CV.objects.create(
            full_name  = request.POST.get('full_name'),
            email      = request.POST.get('email'),
            phone      = request.POST.get('phone'),
            address    = request.POST.get('address'),
            linkedin   = request.POST.get('linkedin', ''),
            objective  = request.POST.get('objective', ''),
            skills     = request.POST.get('skills'),
            template   = request.POST.get('template', '1'),
        )

        # Photo
        if 'photo' in request.FILES:
            cv.photo = request.FILES['photo']
            cv.save()

        # Education (multiple)
        degrees      = request.POST.getlist('degree')
        institutions = request.POST.getlist('institution')
        years        = request.POST.getlist('year')
        results      = request.POST.getlist('result')

        for i in range(len(degrees)):
            if degrees[i]:
                Education.objects.create(
                    cv          = cv,
                    degree      = degrees[i],
                    institution = institutions[i],
                    year        = years[i],
                    result      = results[i] if i < len(results) else '',
                )

        # Experience (multiple)
        positions    = request.POST.getlist('position')
        companies    = request.POST.getlist('company')
        durations    = request.POST.getlist('duration')
        descriptions = request.POST.getlist('description')

        for i in range(len(positions)):
            if positions[i]:
                Experience.objects.create(
                    cv          = cv,
                    position    = positions[i],
                    company     = companies[i],
                    duration    = durations[i],
                    description = descriptions[i] if i < len(descriptions) else '',
                )

        return redirect('preview_cv', cv_id=cv.id)

    return render(request, 'cv_app/create.html')


# ── Preview ──
def preview_cv(request, cv_id):
    cv = get_object_or_404(CV, id=cv_id)
    template_name = f'cv_app/template{cv.template}.html'
    return render(request, template_name, {'cv': cv})


# ── PDF Download ──
def download_pdf(request, cv_id):
    cv = get_object_or_404(CV, id=cv_id)
    template_name = f'cv_app/template{cv.template}.html'

    html_string = render_to_string(template_name, {'cv': cv, 'pdf': True})
    html = HTML(string=html_string, base_url=request.build_absolute_uri())
    pdf  = html.write_pdf()

    response = HttpResponse(pdf, content_type='application/pdf')
    response['Content-Disposition'] = f'attachment; filename="{cv.full_name}_CV.pdf"'
    return response