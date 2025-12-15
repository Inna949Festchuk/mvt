# Инструкция по настройке

## Подготовка данных MBTiles

Перед запуском проекта необходимо подготовить файл с векторными тайлами.

### Вариант 1: Использование готовых тайлов

1. Скачайте готовые MBTiles файлы с одного из источников:
   - [MapTiler Cloud](https://www.maptiler.com/data/) - требуется регистрация
   - [Protomaps](https://protomaps.com/downloads) - бесплатные тайлы
   - Другие источники OpenMapTiles совместимых тайлов

2. Переименуйте файл в `v3.mbtiles` и поместите в директорию `./data/`

### Вариант 2: Генерация тайлов с помощью OpenMapTiles

1. Клонируйте репозиторий OpenMapTiles:
```bash
git clone https://github.com/openmaptiles/openmaptiles.git
cd openmaptiles
```

2. Установите зависимости (Docker и Docker Compose должны быть установлены)

3. Для небольшого региона (например, Албания):
```bash
./quickstart.sh albania
```

4. Для конкретного региона:
```bash
make download area=monaco
make start-db
make import-data
make import-osm
make import-wikidata
make import-sql
make generate-tiles-pg
```

5. Сгенерированный файл будет в `openmaptiles/data/*.mbtiles`
   Скопируйте его в `./data/v3.mbtiles`

### Структура директорий

После подготовки данных структура должна быть следующей:

```
mvt/
├── data/
│   └── v3.mbtiles    # <-- Ваш файл с тайлами
├── media/
│   └── osm_data/     # Создается автоматически
└── ...
```

## Запуск проекта

1. Убедитесь, что файл `v3.mbtiles` находится в `./data/`

2. Запустите контейнеры:
```bash
docker-compose up --build
```

3. Выполните миграции Django (в новом терминале):
```bash
docker-compose exec web python manage.py migrate
```

4. Создайте суперпользователя (опционально):
```bash
docker-compose exec web python manage.py createsuperuser
```

5. Откройте в браузере:
   - Приложение: http://localhost:8000
   - Tileserver: http://localhost:8080

## Настройка стилей

### Загрузка стиля из Maputnik

1. Откройте [Maputnik](https://maplibre.org/maputnik/)
2. Загрузите или создайте стиль
3. Экспортируйте стиль (кнопка Export)
4. Сохраните JSON в `maps/static/style.json`
5. Убедитесь, что в источнике указан правильный URL:
   ```json
   "sources": {
     "openmaptiles": {
       "type": "vector",
       "url": "http://tileserver:8080/data/v3.json"
     }
   }
   ```

### Использование стилей из базы данных

Стили можно загружать через админ-панель Django:
1. Откройте http://localhost:8000/admin
2. Войдите как суперпользователь
3. Добавьте новый стиль в разделе "Maps" -> "Map styles"

## Устранение проблем

### Tileserver не находит файл

- Проверьте, что файл `v3.mbtiles` существует: `ls -lh ./data/v3.mbtiles`
- Проверьте права доступа к файлу
- Посмотрите логи: `docker-compose logs tileserver`

### Карта пустая или не загружается

- Откройте консоль браузера (F12) и проверьте ошибки
- Проверьте доступность tileserver: http://localhost:8080/data/v3.json
- Убедитесь, что стиль правильно настроен

### Ошибки при загрузке данных OSM

- Проверьте подключение к интернету
- Для больших областей процесс может занять много времени
- Проверьте логи: `docker-compose logs web`

## Производительность

- Для больших MBTiles файлов (>1GB) может потребоваться больше памяти
- Увеличьте лимиты Docker если необходимо
- Для генерации тайлов для больших регионов используйте мощный сервер


