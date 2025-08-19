from django.shortcuts import render
from .models import *

# Create your views here.

def HomePage(request):
    mainSlider = MainSliderModel.objects.all()[:1]
    socialIcon = SocialIconModel.objects.all()[:4]
    serviceProject = ServiceProjectModel.objects.all()
    experience = ExperienceModel.objects.all()
    serviceRate = ServiceRateModel.objects.all()
    latestService = LatestServiceModel.objects.all()
    serviceCard = ServiceCardModel.objects.all()
    fSkill = SkillModel.objects.all()
    bSkill = BSkillModel.objects.all()
    education = EducationModel.objects.all()
    experienceImage = ExperienceImageModel.objects.all()
    jobExperience = JobExperienceModel.objects.all()
    supportCompany = SupportCompanyModel.objects.all()
    portfolio = PortfolioModel.objects.all()
    webProject = WebProjectModel.objects.all()
    skill = WebSkillModel.objects.all()
    testimonial = TestimonialModel.objects.all()
    news = NewsModel.objects.all()
    blog = BlogModel.objects.all()
    sidebar = SidebarModel.objects.all()
    contact = ContactModel.objects.all()
    context = {
        'mainSlider' : mainSlider,
        'socialIcon' : socialIcon,
        'serviceProject' : serviceProject,
        'experience' : experience,
        'serviceRate' : serviceRate,
        'latestService' : latestService,
        'serviceCard' : serviceCard,
        'fSkill' : fSkill,
        'bSkill' : bSkill,
        'education' : education,
        'experienceImage' : experienceImage,
        'jobExperience' : jobExperience,
        'supportCompany' : supportCompany,
        'webProject' : webProject,
        'skill' : skill,
        'portfolio' : portfolio,
        'testimonial' : testimonial,
        'news' : news,
        'blog' : blog,
        'sidebar' : sidebar,
        'contact' : contact,
    }
    return render(request,'index.html',context)