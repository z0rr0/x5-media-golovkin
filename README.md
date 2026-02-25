# Кабинет рекламодателя (Django + DRF)

## Что нужно заранее

- Python `3.12+`
- Docker Desktop (с включенным Docker Engine)

## Быстрый старт с нуля (Windows PowerShell)

### 1. Перейти в проект

```powershell
cd C:\Users\User\PycharmProjects\DjangoProject
```

### 2. Создать и активировать виртуальное окружение

```powershell
# TODO: тут видимо опечатка `py -3`?
py -3 -m venv .venv
.\.venv\Scripts\Activate.ps1
```

### 3. Установить зависимости

```powershell
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

### 4. Поднять PostgreSQL в Docker

```powershell
# TODO: зачем --build?
docker compose up --build -d
# TODO: не написано ничего про каталог для данных PostgreSQL postgres_data
docker compose ps
```

Ожидается контейнер `django_ad_db` в статусе `Up`.

### 5. Применить миграции

```powershell
python manage.py migrate
```

### 6. Создать суперпользователя

```powershell
python manage.py createsuperuser
```

### 7. Запустить проект

```powershell
python manage.py runserver
```

## Демо-данные (фикстуры)

После миграций можно загрузить готовые данные для ручной проверки интерфейса и API:

```powershell
python manage.py loaddata ads/fixtures/demo_data.json
```

Тестовые пользователи (пароль для всех: `demo12345`):

- `admin` (superuser)
- `manager1`
- `manager2`

Если нужно загрузить фикстуру на чистую базу:

```powershell
python manage.py flush --no-input
python manage.py migrate
python manage.py loaddata ads/fixtures/demo_data.json
```

## Куда заходить

- Web: `http://127.0.0.1:8000/`
- Admin: `http://127.0.0.1:8000/admin/`
- API v1:
  - `http://127.0.0.1:8000/api/v1/campaigns/`
  - `http://127.0.0.1:8000/api/v1/campaigns/<campaign_pk>/ads/`
  - `http://127.0.0.1:8000/api/v1/ads/<ad_pk>/banners/`

TODO: нет APIs для просмотра отдельных записей по их ID.

## Полезные команды

Остановить БД:

```powershell
# TODO: это не остановить, а польностью удалить контейнер, для остановки `docker compose stop`
docker compose down
```

Сбросить БД (удалить volume и данные):

```powershell
# TODO: как это удаляет данные?
docker compose down -v
```

Проверка проекта:

```powershell
python manage.py check
```
