# Быстрый старт

## Шаг 1: Подготовка данных

**⚠️ Сначала нужно получить файл v3.mbtiles!**

### Быстрый способ (5-10 минут):

```bash
# Клонируйте OpenMapTiles
cd ~
git clone https://github.com/openmaptiles/openmaptiles.git
cd openmaptiles

# Сгенерируйте тайлы для Монако (маленький регион)
./quickstart.sh monaco

# Скопируйте файл в ваш проект
mkdir -p /home/user/Документы/mvt/data
cp data/monaco.mbtiles /home/user/Документы/mvt/data/v3.mbtiles
```

**Другие варианты:** см. файл `HOW_TO_GET_MBTILES.md`

## Шаг 2: Запуск

```bash
docker-compose up --build
```

## Шаг 3: Инициализация базы данных

В новом терминале:

```bash
docker-compose exec web python manage.py migrate
```

## Шаг 4: Открыть в браузере

- Приложение: http://localhost:8000
- Tileserver: http://localhost:8080

## Использование

1. **Просмотр карты**: Откройте http://localhost:8000
2. **Выбор области**: Нажмите "Выбрать область" и перетащите мышью на карте
3. **Загрузка данных OSM**: После выбора области нажмите "Загрузить данные OSM"
4. **Загруженные файлы**: Находятся в `media/osm_data/`

## Примечания

- Для работы нужен файл `v3.mbtiles` в директории `data/`
- Для загрузки данных OSM требуется интернет-соединение
- Большие области могут загружаться долго

