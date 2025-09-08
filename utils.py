import os
import glob
from config import config


def get_supported_files(directory, extensions):
    """
    Получает список файлов с поддерживаемыми расширениями из директории
    """
    files = []
    for ext in extensions:
        files.extend(glob.glob(os.path.join(directory, f"*{ext}")))
        files.extend(glob.glob(os.path.join(directory, f"*{ext.upper()}")))

    return sorted(files)


def clean_temp_directory():
    """
    Очищает временную директорию
    """
    import shutil
    if os.path.exists(config.TEMP_DIR):
        shutil.rmtree(config.TEMP_DIR)
    os.makedirs(config.TEMP_DIR, exist_ok=True)


def format_time(seconds):
    """
    Форматирует время в читаемый вид
    """
    minutes, seconds = divmod(int(seconds), 60)
    hours, minutes = divmod(minutes, 60)
    return f"{hours:02d}:{minutes:02d}:{seconds:02d}"


def validate_paths():
    """
    Проверяет существование необходимых директорий
    """
    required_dirs = [config.INPUT_IMAGES_DIR, config.INPUT_AUDIO_DIR, config.OUTPUT_DIR]
    for directory in required_dirs:
        if not os.path.exists(directory):
            os.makedirs(directory, exist_ok=True)