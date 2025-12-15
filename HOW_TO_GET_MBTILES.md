# Где взять файл v3.mbtiles?

## 🎯 Быстрые варианты (рекомендуется)

### Вариант 1: Скачать готовый файл для тестирования

**Для небольшого региона (быстро, ~50-200 МБ):**

1. **OpenMapTiles Quickstart** - самый простой способ:
```bash
# Клонируйте OpenMapTiles
git clone https://github.com/openmaptiles/openmaptiles.git
cd openmaptiles

# Скачайте и сгенерируйте тайлы для небольшого региона (например, Монако)
./quickstart.sh monaco

# Файл будет в data/monaco.mbtiles
# Скопируйте его в ваш проект:
cp data/monaco.mbtiles /home/user/Документы/mvt/data/v3.mbtiles
```

2. **Другие небольшие регионы для тестирования:**
   - `albania` - Албания (~100 МБ)
   - `andorra` - Андорра (~10 МБ)
   - `liechtenstein` - Лихтенштейн (~5 МБ)
   - `monaco` - Монако (~5 МБ)
   - `luxembourg` - Люксембург (~50 МБ)

### Вариант 2: Использовать готовые тайлы из интернета

**Бесплатные источники:**

1. **Protomaps** (https://protomaps.com/downloads)
   - Бесплатные тайлы для разных регионов
   - Формат PMTiles (можно конвертировать в MBTiles)

2. **MapTiler Cloud** (https://www.maptiler.com/data/)
   - Требуется регистрация
   - Есть бесплатный тариф
   - Готовые тайлы для разных стран

3. **OpenMapTiles Downloads**
   - Некоторые готовые тайлы доступны на GitHub релизах
   - Проверьте: https://github.com/openmaptiles/openmaptiles/releases

### Вариант 3: Сгенерировать для своего региона

**Для конкретного региона (например, Москва или Россия):**

```bash
# Клонируйте OpenMapTiles
git clone https://github.com/openmaptiles/openmaptiles.git
cd openmaptiles

# Скачайте данные для региона
make download area=moscow  # или russia, или другой регион

# Запустите процесс генерации
make start-db
make import-data
make import-osm
make import-wikidata
make import-sql
make generate-tiles-pg

# Файл будет в data/*.mbtiles
# Скопируйте в ваш проект
cp data/*.mbtiles /home/user/Документы/mvt/data/v3.mbtiles
```

**Доступные регионы:**
```bash
# Посмотреть список доступных регионов
make list-geofabrik
```

## 📋 Пошаговая инструкция для быстрого старта

### Самый простой способ (5-10 минут):

1. **Установите Docker и Docker Compose** (если еще не установлены)

2. **Клонируйте OpenMapTiles:**
```bash
cd ~
git clone https://github.com/openmaptiles/openmaptiles.git
cd openmaptiles
```

3. **Сгенерируйте тайлы для маленького региона:**
```bash
./quickstart.sh monaco
```
Это займет 5-10 минут и создаст файл `data/monaco.mbtiles`

4. **Скопируйте файл в ваш проект:**
```bash
cp data/monaco.mbtiles /home/user/Документы/mvt/data/v3.mbtiles
```

5. **Готово!** Теперь можно запускать ваш проект:
```bash
cd /home/user/Документы/mvt
docker-compose up --build
```

## 🔧 Альтернативные способы

### Использование TileServer GL с онлайн тайлами (для тестирования)

Если у вас нет MBTiles файла, можно временно использовать онлайн источник:

1. Отредактируйте `maps/templates/maps/index.html`
2. Замените источник на онлайн тайлы (например, от MapTiler)
3. **Внимание:** это не будет оффлайн решением

### Создание минимального тестового файла

Для тестирования можно создать минимальный MBTiles файл с помощью инструментов OpenMapTiles для очень маленькой области.

## ⚠️ Важные замечания

1. **Размер файлов:**
   - Маленький регион (Монако): ~5-10 МБ
   - Средний регион (Албания): ~100-200 МБ
   - Большой регион (Россия): ~5-10 ГБ
   - Вся планета: ~50+ ГБ

2. **Время генерации:**
   - Маленький регион: 5-10 минут
   - Средний регион: 30-60 минут
   - Большой регион: несколько часов
   - Вся планета: несколько дней

3. **Требования к системе:**
   - Для маленьких регионов: 4 ГБ RAM
   - Для средних регионов: 8 ГБ RAM
   - Для больших регионов: 16+ ГБ RAM

## 🎓 Рекомендации

**Для начала работы:**
- Используйте `quickstart.sh monaco` - самый быстрый способ получить рабочий файл
- Файл будет маленьким (~5-10 МБ) и подойдет для тестирования

**Для продакшена:**
- Генерируйте тайлы для нужного вам региона
- Используйте готовые тайлы от коммерческих провайдеров, если нужна высокая производительность

## 📚 Полезные ссылки

- [OpenMapTiles GitHub](https://github.com/openmaptiles/openmaptiles)
- [OpenMapTiles Documentation](https://openmaptiles.org/docs/)
- [MapTiler Data](https://www.maptiler.com/data/)
- [Protomaps Downloads](https://protomaps.com/downloads)
- [Geofabrik Downloads](https://download.geofabrik.de/) - источник OSM данных


