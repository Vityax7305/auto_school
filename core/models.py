from django.db import models
from django.core.validators import FileExtensionValidator
from ckeditor.fields import RichTextField

class CorePage(models.Model):
    title = models.CharField("Название раздела", max_length=200, blank=True)
    content = RichTextField("Текст страницы", blank=True, null=True, config_name='default')

    class Meta:
        abstract = True

    def __str__(self):
        return self.title or "Без названия"

class BasicInformation(CorePage):
    full_name = models.CharField("Полное наименование", max_length=500)
    short_name = models.CharField("Сокращённое наименование", max_length=200, blank=True)
    creation_date = models.DateField("Дата создания")
    founder = models.CharField("Учредитель", max_length=500)
    address = models.CharField("Адрес", max_length=500)
    branches = models.TextField("Филиалы", blank=True)
    work_schedule = models.CharField("Режим работы", max_length=300)
    phone = models.CharField("Телефон", max_length=20)
    email = models.EmailField("Электронная почта")

    class Meta:
        verbose_name = "Основные сведения"
        verbose_name_plural = "Основные сведения"

class StructureAndGovernance(CorePage):
    structure_text = RichTextField("Описание структуры", blank=True)
    divisions = RichTextField("Структурные подразделения", blank=True)

    class Meta:
        verbose_name = "Структура и органы управления"
        verbose_name_plural = "Структура и органы управления"

class DocumentCategory(models.Model):
    name = models.CharField("Название категории", max_length=200)
    order = models.PositiveIntegerField("Порядок", default=0)

    class Meta:
        verbose_name = "Категория документов"
        verbose_name_plural = "Категории документов"
        ordering = ['order']

    def __str__(self):
        return self.name

class Document(models.Model):
    category = models.ForeignKey(DocumentCategory, on_delete=models.SET_NULL, null=True, blank=True, verbose_name="Категория")
    title = models.CharField("Название документа", max_length=300)
    file = models.FileField("Файл (PDF)", upload_to='documents/', validators=[FileExtensionValidator(allowed_extensions=['pdf'])])
    uploaded_at = models.DateTimeField("Дата загрузки", auto_now_add=True)
    is_active = models.BooleanField("Отображать на сайте", default=True)

    class Meta:
        verbose_name = "Документ"
        verbose_name_plural = "Документы"

    def __str__(self):
        return self.title

class TrainingCategory(models.Model):
    """Категория транспортного средства (A, B, C, D и т.д.)"""
    name = models.CharField("Название категории", max_length=10, help_text="Например: A, B, C, D, BE, CE")
    description = models.TextField("Описание", blank=True)
    order = models.PositiveIntegerField("Порядок", default=0)

    class Meta:
        verbose_name = "Категория обучения"
        verbose_name_plural = "Категории обучения"
        ordering = ['order']

    def __str__(self):
        return self.name

class Price(models.Model):
    """Цена за обучение на категорию"""
    category = models.ForeignKey(TrainingCategory, on_delete=models.CASCADE, verbose_name="Категория")
    name = models.CharField("Название тарифа", max_length=200, help_text="Например: 'Базовый', 'Интенсив'")
    price = models.DecimalField("Стоимость, руб.", max_digits=10, decimal_places=2)
    description = models.TextField("Что входит", blank=True)
    is_active = models.BooleanField("Актуально", default=True)
    order = models.PositiveIntegerField("Порядок", default=0)

    class Meta:
        verbose_name = "Цена"
        verbose_name_plural = "Цены"
        ordering = ['category__order', 'order']

    def __str__(self):
        return f"{self.category.name} – {self.name} ({self.price} ₽)"

class Education(CorePage):
    programs = RichTextField("Реализуемые программы", blank=True,
                             help_text="Опишите категории (A, B, C, D), сроки и стоимость")
    plans = RichTextField("Учебные планы", blank=True,
                          help_text="Теоретическая и практическая части")
    calendar = RichTextField("Календарный учебный график", blank=True)
    students_count = models.IntegerField("Численность обучающихся", default=0)
    languages = models.CharField("Языки обучения", max_length=300, default="Русский")

    class Meta:
        verbose_name = "Образование"
        verbose_name_plural = "Образование"

class EducationalStandards(CorePage):
    fgos_list = RichTextField("Применяемые стандарты", blank=True,
                              help_text="Профессиональные стандарты, примерные программы")

    class Meta:
        verbose_name = "Образовательные стандарты"
        verbose_name_plural = "Образовательные стандарты"

class StaffMember(models.Model):
    POSITION_CHOICES = [
        ('head', 'Руководитель'),
        ('deputy', 'Заместитель руководителя'),
        ('instructor', 'Инструктор по вождению'),
        ('teacher', 'Преподаватель теории'),
    ]
    full_name = models.CharField("ФИО", max_length=200)
    position = models.CharField("Должность", max_length=100, choices=POSITION_CHOICES)
    qualification = models.CharField("Квалификация", max_length=200, blank=True)
    contact_info = models.CharField("Контактные данные", max_length=300, blank=True)
    photo = models.ImageField("Фотография", upload_to='staff/', blank=True, null=True)
    order = models.PositiveIntegerField("Порядок", default=0)

    class Meta:
        verbose_name = "Сотрудник"
        verbose_name_plural = "Руководство и инструкторы"
        ordering = ['order', 'full_name']

    def __str__(self):
        return self.full_name

class MaterialSupport(CorePage):
    class Meta:
        verbose_name = "Материально-техническое обеспечение"
        verbose_name_plural = "Материально-техническое обеспечение"

class ScholarshipsAndSupport(CorePage):
    class Meta:
        verbose_name = "Стипендии и меры поддержки"
        verbose_name_plural = "Стипендии и меры поддержки"

class PaidServices(CorePage):
    class Meta:
        verbose_name = "Платные образовательные услуги"
        verbose_name_plural = "Платные образовательные услуги"

class FinancialActivity(CorePage):
    class Meta:
        verbose_name = "Финансово-хозяйственная деятельность"
        verbose_name_plural = "Финансово-хозяйственная деятельность"

class Vacancies(CorePage):
    class Meta:
        verbose_name = "Вакантные места"
        verbose_name_plural = "Вакантные места"

class AccessibleEnvironment(CorePage):
    class Meta:
        verbose_name = "Доступная среда"
        verbose_name_plural = "Доступная среда"

class InternationalCooperation(CorePage):
    class Meta:
        verbose_name = "Международное сотрудничество"
        verbose_name_plural = "Международное сотрудничество"

class ContactInfo(models.Model):
    """Контактная информация автошколы"""
    address = models.CharField("Адрес", max_length=500)
    phone = models.CharField("Телефон", max_length=20)
    email = models.EmailField("Электронная почта")
    work_schedule = models.CharField("Режим работы", max_length=300)
    additional_info = RichTextField("Дополнительная информация", blank=True, null=True)

    class Meta:
        verbose_name = "Контакты"
        verbose_name_plural = "Контакты"

    def __str__(self):
        return "Контактная информация"