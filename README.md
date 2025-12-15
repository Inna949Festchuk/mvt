# Оффлайн карты с векторными тайлами

Django проект для оффлайн отображения карт на основе векторных тайлов (MBTiles) с использованием OpenMapTiles схемы и MapLibre GL JS.

## Возможности

- 🗺️ Отображение векторных карт через tileserver-gl
- 📦 Поддержка формата MBTiles
- 🎨 Стилизация карт через JSON (совместимо с Maputnik)
- 📥 Загрузка данных OSM для выбранной области через OverpassAPI
- 🖱️ Интерактивный выбор области на карте с растягивающейся рамкой
- 🐳 Полная контейнеризация через Docker и Docker Compose

## Требования

- Docker 20.10+
- Docker Compose 1.29+

## Быстрый старт

### 1. Клонирование и подготовка

```bash
cd /home/user/Документы/mvt
```

### 2. Подготовка данных MBTiles

**⚠️ ВАЖНО:** Перед запуском необходимо получить файл `v3.mbtiles`!

Поместите файл `v3.mbtiles` в директорию `./data/`. 

**Самый быстрый способ получить файл:**

```bash
# Клонируйте OpenMapTiles
git clone https://github.com/openmaptiles/openmaptiles.git
cd openmaptiles

# Сгенерируйте тайлы для маленького региона (5-10 минут)
./quickstart.sh monaco

# Скопируйте файл в ваш проект
cp data/monaco.mbtiles /home/user/Документы/mvt/data/v3.mbtiles
```

**Другие варианты:**
- Скачать готовые тайлы с [MapTiler](https://www.maptiler.com/data/)
- Использовать [Protomaps](https://protomaps.com/downloads)
- Подробная инструкция: см. файл `HOW_TO_GET_MBTILES.md`

Пример структуры:
```
data/
  └── v3.mbtiles
```

### 3. Запуск проекта

```bash
docker-compose up --build
```

Проект будет доступен по адресу:
- Django приложение: http://localhost:8000
- Tileserver GL: http://localhost:8080

### 4. Первоначальная настройка Django

```bash
docker-compose exec web python manage.py migrate
docker-compose exec web python manage.py createsuperuser
```

## Использование

### Отображение карты

Откройте http://localhost:8000 в браузере. Вы увидите интерактивную карту с векторными тайлами.

### Загрузка данных OSM для области

1. Нажмите кнопку "Выбрать область"
2. Нажмите и перетащите мышью на карте, чтобы выбрать область
3. Нажмите "Загрузить данные OSM"
4. Данные будут загружены через OverpassAPI и сохранены в `media/osm_data/`

### Настройка стилей

Стили карты можно редактировать в `maps/static/style.json` или загружать через админ-панель Django.

## Структура проекта

```
mvt/
├── manage.py
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
├── tileserver-config.json
├── mvt_project/          # Настройки Django
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── maps/                 # Приложение карт
│   ├── models.py
│   ├── views.py
│   ├── urls.py
│   ├── templates/
│   │   └── maps/
│   │       └── index.html
│   └── static/
│       └── style.json
└── data/                 # MBTiles файлы (создать вручную)
    └── v3.mbtiles
```

## Конфигурация

### Переменные окружения

В `docker-compose.yml` можно настроить:

- `TILESERVER_URL` - URL tileserver (по умолчанию: http://tileserver:8080)
- `OVERPASS_API_URL` - URL Overpass API (по умолчанию: https://overpass-api.de/api/interpreter)
- `DEBUG` - Режим отладки Django

### Tileserver конфигурация

Настройки tileserver находятся в `tileserver-config.json`. Здесь можно:

- Указать пути к MBTiles файлам
- Настроить стили
- Установить максимальный zoom уровень

## Генерация MBTiles

Для генерации собственных MBTiles файлов используйте [OpenMapTiles Tools](https://github.com/openmaptiles/openmaptiles-tools):

```bash
# Клонирование OpenMapTiles
git clone https://github.com/openmaptiles/openmaptiles.git
cd openmaptiles

# Быстрый старт для региона
./quickstart.sh albania

# Или для всей планеты (очень долго!)
make download area=planet
make generate-tiles-pg
```

Сгенерированный файл `.mbtiles` скопируйте в `./data/v3.mbtiles`.

## Разработка

### Локальная разработка без Docker

```bash
# Установка зависимостей
pip install -r requirements.txt

# Миграции
python manage.py migrate

# Запуск сервера
python manage.py runserver
```

### Добавление новых стилей

1. Экспортируйте стиль из Maputnik (https://maplibre.org/maputnik/)
2. Сохраните JSON в `maps/static/style.json`
3. Обновите URL источника тайлов в стиле на `http://tileserver:8080/data/v3.json`

## Устранение неполадок

### Tileserver не запускается

- Убедитесь, что файл `v3.mbtiles` существует в `./data/`
- Проверьте логи: `docker-compose logs tileserver`

### Карта не отображается

- Проверьте консоль браузера на наличие ошибок
- Убедитесь, что tileserver доступен: http://localhost:8080/data/v3.json
- Проверьте настройки CORS в tileserver

### Ошибки загрузки данных OSM

- Проверьте доступность интернета
- Убедитесь, что OverpassAPI доступен
- Для больших областей может потребоваться больше времени

## Лицензия

Проект использует:
- OpenMapTiles (BSD License)
- OpenStreetMap данные (ODbL)
- MapLibre GL JS (BSD 2-Clause)

## Ссылки

- [OpenMapTiles](https://github.com/openmaptiles/openmaptiles)
- [Tileserver GL](https://github.com/maptiler/tileserver-gl)
- [MapLibre GL JS](https://github.com/maplibre/maplibre-gl-js)
- [Maputnik](https://maplibre.org/maputnik/)

