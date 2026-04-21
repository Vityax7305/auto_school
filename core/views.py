from django.views.generic import TemplateView
from .models import (
    BasicInformation, StructureAndGovernance, DocumentCategory, Education,
    EducationalStandards, StaffMember, MaterialSupport, ScholarshipsAndSupport,
    PaidServices, FinancialActivity, Vacancies, AccessibleEnvironment,
    InternationalCooperation, TrainingCategory, Price, ContactInfo
)

class HomePageView(TemplateView):
    template_name = 'core/home.html'

class SectionView(TemplateView):
    template_name = 'core/section.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        section_name = self.kwargs.get('section')

        models_map = {
            'basic': BasicInformation,
            'structure': StructureAndGovernance,
            'documents': DocumentCategory,
            'education': Education,
            'standards': EducationalStandards,
            'staff': StaffMember,
            'material': MaterialSupport,
            'scholarships': ScholarshipsAndSupport,
            'paid': PaidServices,
            'financial': FinancialActivity,
            'vacancies': Vacancies,
            'accessible': AccessibleEnvironment,
            'international': InternationalCooperation,
            'categories': TrainingCategory,
            'prices': Price,
            'contacts': ContactInfo,
        }

        titles = {
            'basic': 'Основные сведения',
            'structure': 'Структура и органы управления',
            'documents': 'Документы',
            'education': 'Образование',
            'standards': 'Образовательные стандарты',
            'staff': 'Руководство и инструкторы',
            'material': 'Материально-техническое обеспечение',
            'scholarships': 'Стипендии и меры поддержки',
            'paid': 'Платные образовательные услуги',
            'financial': 'Финансово-хозяйственная деятельность',
            'vacancies': 'Вакантные места',
            'accessible': 'Доступная среда',
            'international': 'Международное сотрудничество',
            'categories': 'Категории обучения',
            'prices': 'Стоимость обучения',
            'contacts': 'Контакты',
        }

        context['section_title'] = titles.get(section_name, 'Раздел')
        model = models_map.get(section_name)

        if model:
            if section_name == 'documents':
                context['categories'] = DocumentCategory.objects.prefetch_related('document_set').all()
            elif section_name == 'staff':
                context['staff_members'] = StaffMember.objects.all()
            elif section_name == 'education':
                context['object'] = Education.objects.first()
                context['training_categories'] = TrainingCategory.objects.prefetch_related('price_set').all()
            elif section_name == 'categories':
                context['training_categories'] = TrainingCategory.objects.prefetch_related('price_set').all()
            elif section_name == 'prices':
                context['prices'] = Price.objects.filter(is_active=True).select_related('category').order_by('category__order', 'order')
            elif section_name == 'contacts':
                context['object'] = ContactInfo.objects.first()
            else:
                context['object'] = model.objects.first()

        return context