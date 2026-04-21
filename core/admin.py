from django.contrib import admin
from django.utils.html import format_html
from .models import (
    BasicInformation, StructureAndGovernance, DocumentCategory, Document,
    Education, EducationalStandards, StaffMember, MaterialSupport,
    ScholarshipsAndSupport, PaidServices, FinancialActivity, Vacancies,
    AccessibleEnvironment, InternationalCooperation, TrainingCategory, Price,
    ContactInfo
)

class SchoolAdminSite(admin.AdminSite):
    site_header = "Администрирование автошколы"
    site_title = "Панель управления"
    index_title = "Управление разделами сайта"

    def get_app_list(self, request, app_label=None):
        app_list = super().get_app_list(request, app_label)

        if app_label and app_label != 'core':
            return app_list

        app_list = [app for app in app_list if app['app_label'] != 'core']

        custom_app = {
            'name': 'Сведения об образовательной организации',
            'app_label': 'sveden',
            'app_url': '/admin/core/',
            'has_module_perms': True,
            'models': []
        }

        models_order = [
            ('Основные сведения', BasicInformation),
            ('Структура и органы управления', StructureAndGovernance),
            ('Документы', DocumentCategory),
            ('Образование', Education),
            ('Образовательные стандарты', EducationalStandards),
            ('Руководство и инструкторы', StaffMember),
            ('Категории обучения', TrainingCategory),
            ('Цены', Price),
            ('Контакты', ContactInfo),
            ('Материально-техническое обеспечение', MaterialSupport),
            ('Стипендии и меры поддержки', ScholarshipsAndSupport),
            ('Платные образовательные услуги', PaidServices),
            ('Финансово-хозяйственная деятельность', FinancialActivity),
            ('Вакантные места', Vacancies),
            ('Доступная среда', AccessibleEnvironment),
            ('Международное сотрудничество', InternationalCooperation),
        ]

        for name, model in models_order:
            perms = {
                'add': request.user.has_perm(f'core.add_{model._meta.model_name}'),
                'change': request.user.has_perm(f'core.change_{model._meta.model_name}'),
                'delete': request.user.has_perm(f'core.delete_{model._meta.model_name}'),
                'view': request.user.has_perm(f'core.view_{model._meta.model_name}'),
            }
            custom_app['models'].append({
                'name': name,
                'object_name': model._meta.object_name,
                'admin_url': f'/admin/core/{model._meta.model_name}/',
                'add_url': f'/admin/core/{model._meta.model_name}/add/',
                'perms': perms,
            })

        app_list.insert(0, custom_app)
        return app_list

admin_site = SchoolAdminSite(name='school_custom')

class DocumentInline(admin.TabularInline):
    model = Document
    extra = 1

@admin.register(DocumentCategory, site=admin_site)
class DocumentCategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'order')
    list_editable = ('order',)
    inlines = [DocumentInline]
    search_fields = ('name',)

@admin.register(Document, site=admin_site)
class DocumentAdmin(admin.ModelAdmin):
    list_display = ('title', 'category', 'uploaded_at', 'is_active', 'download_link')
    list_filter = ('category', 'is_active', 'uploaded_at')
    search_fields = ('title',)
    list_editable = ('is_active',)

    def download_link(self, obj):
        if obj.file:
            return format_html("<a href='{}' target='_blank'>📄 Скачать</a>", obj.file.url)
        return "-"
    download_link.short_description = "Ссылка"

@admin.register(StaffMember, site=admin_site)
class StaffMemberAdmin(admin.ModelAdmin):
    list_display = ('full_name', 'position', 'qualification', 'order')
    list_filter = ('position',)
    search_fields = ('full_name',)
    list_editable = ('order', 'position', 'qualification')
    fieldsets = (
        ('Основная информация', {'fields': ('full_name', 'position', 'qualification', 'photo')}),
        ('Контакты и порядок', {'fields': ('contact_info', 'order')}),
    )

@admin.register(TrainingCategory, site=admin_site)
class TrainingCategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'description', 'order')
    list_editable = ('order',)
    search_fields = ('name',)

@admin.register(Price, site=admin_site)
class PriceAdmin(admin.ModelAdmin):
    list_display = ('category', 'name', 'price', 'is_active', 'order')
    list_filter = ('category', 'is_active')
    list_editable = ('price', 'is_active', 'order')
    search_fields = ('name',)

@admin.register(ContactInfo, site=admin_site)
class ContactInfoAdmin(admin.ModelAdmin):
    list_display = ('address', 'phone', 'email', 'work_schedule')
    search_fields = ('address', 'phone', 'email')

# Регистрация текстовых моделей
admin_site.register(BasicInformation)
admin_site.register(StructureAndGovernance)
admin_site.register(Education)
admin_site.register(EducationalStandards)
admin_site.register(MaterialSupport)
admin_site.register(ScholarshipsAndSupport)
admin_site.register(PaidServices)
admin_site.register(FinancialActivity)
admin_site.register(Vacancies)
admin_site.register(AccessibleEnvironment)
admin_site.register(InternationalCooperation)