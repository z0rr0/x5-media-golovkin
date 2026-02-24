from django.conf import settings
from django.contrib.auth.models import AbstractUser
from django.core.exceptions import ValidationError
from django.core.validators import (
    FileExtensionValidator,
    MaxValueValidator,
    MinValueValidator,
    RegexValidator,
)
from django.db import models
from django.utils.translation import gettext_lazy as _


PHONE_VALIDATOR = RegexValidator(
    regex=r'^\+?[\d\s\-()]+$',
    message='Phone number must contain only digits, spaces, +, -, and parentheses.',
)


class User(AbstractUser):
    """Пользователь рекламного кабинета."""

    position = models.CharField(
        max_length=255,
        verbose_name='Должность',
        help_text='Обязательное поле. Укажите должность пользователя (до 255 символов).',
    )
    phone = models.CharField(
        max_length=32,
        blank=True,
        validators=[PHONE_VALIDATOR],
        verbose_name='Телефон',
        help_text='Необязательное поле. Допустимы цифры, пробелы, +, -, скобки.',
    )

    class Meta:
        verbose_name = 'Пользователь'
        verbose_name_plural = 'Пользователи'

    def __str__(self) -> str:
        return self.get_username()


class Campaign(models.Model):
    """Рекламная кампания пользователя."""

    class Strategy(models.TextChoices):
        MAX_IMPRESSIONS = 'max', _('Maximum impressions')
        EVEN = 'even', _('Even budget distribution')

    name = models.CharField(
        max_length=255,
        verbose_name='Название',
        help_text='Название рекламной кампании.',
    )
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='campaigns',
        verbose_name='Пользователь',
        help_text='Владелец кампании.',
    )
    start_date = models.DateField(
        verbose_name='Дата старта',
        help_text='Дата начала рекламной кампании.',
    )
    end_date = models.DateField(
        verbose_name='Дата завершения',
        help_text='Дата окончания кампании (не раньше даты старта).',
    )
    budget = models.DecimalField(
        max_digits=12,
        decimal_places=2,
        verbose_name='Бюджет',
        help_text='Общий бюджет кампании.',
    )
    strategy = models.CharField(
        max_length=10,
        choices=Strategy.choices,
        verbose_name='Стратегия трат',
        help_text='Стратегия расходования бюджета.',
    )
    max_impressions_per_day = models.PositiveIntegerField(
        null=True,
        blank=True,
        validators=[MinValueValidator(0), MaxValueValidator(1_000_000)],
        verbose_name='Максимум показов в день',
        help_text='0-1000000. Заполняется только для стратегии "максимальные показы".',
    )
    targeting = models.JSONField(
        default=dict,
        blank=True,
        verbose_name='Таргетинги',
        help_text='Произвольный JSON с условиями таргетинга.',
    )
    created_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name='Дата создания',
        help_text='Дата и время создания записи.',
    )

    class Meta:
        ordering = ['id']
        verbose_name = 'Кампания'
        verbose_name_plural = 'Кампании'

    def clean(self) -> None:
        errors: dict[str, str] = {}
        if self.end_date and self.start_date and self.end_date < self.start_date:
            errors['end_date'] = 'End date cannot be earlier than start date.'
        if self.strategy == self.Strategy.MAX_IMPRESSIONS:
            if self.max_impressions_per_day is None:
                errors['max_impressions_per_day'] = 'Required for maximum impressions strategy.'
        else:
            if self.max_impressions_per_day is not None:
                errors['max_impressions_per_day'] = 'Must be empty for even budget strategy.'
        if errors:
            raise ValidationError(errors)

    def __str__(self) -> str:
        return self.name


class Ad(models.Model):
    """Рекламное объявление внутри кампании."""

    class Placement(models.TextChoices):
        SITE = 'site', _('Website')
        APP = 'app', _('Mobile app')
        STORE_SCREEN = 'store_screen', _('Store screen')

    name = models.CharField(
        max_length=255,
        verbose_name='Название',
        help_text='Название рекламного объявления.',
    )
    campaign = models.ForeignKey(
        Campaign,
        on_delete=models.CASCADE,
        related_name='ads',
        verbose_name='Кампания',
        help_text='Кампания, к которой относится объявление.',
    )
    placement = models.CharField(
        max_length=20,
        choices=Placement.choices,
        verbose_name='Место размещения',
        help_text='Где будет показано объявление: сайт, мобильное приложение или экран в магазине.',
    )
    url = models.URLField(
        verbose_name='URL объекта',
        help_text='Ссылка на рекламируемый объект.',
    )
    text = models.TextField(
        verbose_name='Текст объявления',
        help_text='Текст рекламного объявления.',
    )
    created_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name='Дата создания',
        help_text='Дата и время создания записи.',
    )

    class Meta:
        ordering = ['id']
        verbose_name = 'Объявление'
        verbose_name_plural = 'Объявления'

    def __str__(self) -> str:
        return self.name


class Banner(models.Model):
    """Баннер рекламного объявления."""

    class Status(models.TextChoices):
        ACTIVE = 'active', _('Active')
        ARCHIVED = 'archived', _('Archived')

    ad = models.ForeignKey(
        Ad,
        on_delete=models.CASCADE,
        related_name='banners',
        verbose_name='Объявление',
        help_text='Объявление, к которому относится баннер.',
    )
    external_id = models.CharField(
        max_length=64,
        unique=True,
        verbose_name='Внешний ID',
        help_text='Сквозной внешний идентификатор баннера.',
    )
    width = models.PositiveIntegerField(
        validators=[MinValueValidator(1), MaxValueValidator(20_000)],
        verbose_name='Ширина',
        help_text='Ширина баннера (1-20000).',
    )
    height = models.PositiveIntegerField(
        validators=[MinValueValidator(1), MaxValueValidator(20_000)],
        verbose_name='Высота',
        help_text='Высота баннера (1-20000).',
    )
    file = models.FileField(
        upload_to='banners/',
        validators=[FileExtensionValidator(['gif', 'png', 'jpg', 'jpeg', 'htm', 'html'])],
        verbose_name='Файл',
        help_text='Файл баннера (gif, png, jpg, jpeg, htm, html). Хранится в MEDIA_ROOT.',
    )
    status = models.CharField(
        max_length=10,
        choices=Status.choices,
        default=Status.ACTIVE,
        verbose_name='Статус',
        help_text='Статус баннера: активен или архивирован.',
    )
    created_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name='Дата создания',
        help_text='Дата и время создания записи.',
    )

    class Meta:
        ordering = ['id']
        verbose_name = 'Баннер'
        verbose_name_plural = 'Баннеры'

    def __str__(self) -> str:
        return self.external_id
