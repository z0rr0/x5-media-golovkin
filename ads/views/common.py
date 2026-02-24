from django.contrib.auth.mixins import LoginRequiredMixin, PermissionRequiredMixin


class ProtectedPermissionView(LoginRequiredMixin, PermissionRequiredMixin):
    """
    Базовый миксин для web-вьюх кабинета.

    Все наследники требуют:
    - авторизацию пользователя;
    - наличие нужного model permission в permission_required.
    """

    pass
