import json
import os
import requests
from django.shortcuts import render
from django.http import JsonResponse, HttpResponse
from django.conf import settings
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_http_methods


def index(request):
    """Главная страница с картой"""
    return render(request, 'maps/index.html', {
        'tileserver_url': settings.TILESERVER_URL,
    })


@csrf_exempt
@require_http_methods(["POST"])
def download_area(request):
    """
    Загрузка данных OSM для выбранной области через OverpassAPI
    """
    try:
        data = json.loads(request.body)
        bbox = data.get('bbox')
        
        if not bbox or len(bbox) != 4:
            return JsonResponse({'error': 'Неверный формат bbox'}, status=400)
        
        min_lon, min_lat, max_lon, max_lat = bbox
        
        # Overpass QL запрос для получения всех данных в области
        # Используем более эффективный запрос с ограничением по bbox
        overpass_query = f"""
        [out:xml][timeout:300];
        (
          node({min_lat},{min_lon},{max_lat},{max_lon});
          way({min_lat},{min_lon},{max_lat},{max_lon});
          relation({min_lat},{min_lon},{max_lat},{max_lon});
        );
        (._;>;);
        out meta;
        """
        
        # Отправка запроса к Overpass API
        try:
            response = requests.post(
                settings.OVERPASS_API_URL,
                data={'data': overpass_query},
                timeout=600,
                headers={'Content-Type': 'application/x-www-form-urlencoded'}
            )
        except requests.exceptions.Timeout:
            return JsonResponse({
                'error': 'Превышено время ожидания ответа от Overpass API',
                'details': 'Попробуйте выбрать меньшую область'
            }, status=504)
        except requests.exceptions.RequestException as e:
            return JsonResponse({
                'error': 'Ошибка подключения к Overpass API',
                'details': str(e)
            }, status=503)
        
        if response.status_code != 200:
            return JsonResponse({
                'error': f'Ошибка Overpass API: {response.status_code}',
                'details': response.text[:500]
            }, status=500)
        
        # Сохранение результата во временный файл
        os.makedirs(settings.MEDIA_ROOT / 'osm_data', exist_ok=True)
        filename = f"area_{min_lon}_{min_lat}_{max_lon}_{max_lat}.osm"
        filepath = settings.MEDIA_ROOT / 'osm_data' / filename
        
        with open(filepath, 'wb') as f:
            f.write(response.content)
        
        return JsonResponse({
            'success': True,
            'message': 'Данные успешно загружены',
            'filename': filename,
            'filepath': f"/media/osm_data/{filename}",
            'bbox': bbox
        })
        
    except json.JSONDecodeError:
        return JsonResponse({'error': 'Неверный JSON'}, status=400)
    except Exception as e:
        return JsonResponse({'error': str(e)}, status=500)


def get_style(request):
    """Получение стиля карты"""
    # Можно расширить для загрузки стилей из базы данных
    style_path = os.path.join(settings.BASE_DIR, 'maps', 'static', 'style.json')
    
    if os.path.exists(style_path):
        with open(style_path, 'r', encoding='utf-8') as f:
            style = json.load(f)
        # Заменяем URL на правильный для браузера
        if 'sources' in style and 'openmaptiles' in style['sources']:
            style['sources']['openmaptiles']['url'] = f'{settings.TILESERVER_URL}/data/v3.json'
        return JsonResponse(style)
    else:
        # Возвращаем базовый стиль
        return JsonResponse({
            'version': 8,
            'sources': {
                'openmaptiles': {
                    'type': 'vector',
                    'url': f'{settings.TILESERVER_URL}/data/v3.json'
                }
            },
            'layers': []
        })

