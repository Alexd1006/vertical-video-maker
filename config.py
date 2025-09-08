import os
from enum import Enum


class BackgroundType(Enum):
    BLACK = "black"
    WHITE = "white"
    BLUR = "blur"
    COLOR = "color"


class AppConfig:
    def __init__(self):
        # Разрешение видео (вертикальное 9:16)
        self.VIDEO_WIDTH = 1080
        self.VIDEO_HEIGHT = 1920
        self.VIDEO_FPS = 30

        # Длительность отображения изображений
        self.IMAGE_DURATION = 4.0  # секунды
        self.TRANSITION_DURATION = 0.5  # длительность перехода

        # Настройки фона
        self.BACKGROUND_TYPE = BackgroundType.BLACK
        self.BACKGROUND_COLOR = (0, 0, 0)  # RGB цвет

        # Настройки аудио
        self.AUDIO_FADE_DURATION = 1.0
        self.AUDIO_LOOP = True

        # Пути (убедитесь, что это директории, а не файлы)
        self.INPUT_IMAGES_DIR = "input/images"
        self.INPUT_AUDIO_DIR = "input/audio"  # Директория, а не файл!
        self.OUTPUT_DIR = "output"
        self.TEMP_DIR = "temp"

        # Поддерживаемые форматы
        self.SUPPORTED_IMAGE_FORMATS = ['.jpg', '.jpeg', '.png']
        self.SUPPORTED_AUDIO_FORMATS = ['.mp3', '.wav', '.m4a']

        # Настройки экспорта
        self.VIDEO_CODEC = 'libx264'
        self.AUDIO_CODEC = 'aac'
        self.VIDEO_PRESET = 'medium'
        self.VIDEO_BITRATE = '8000k'

        # Дополнительные опции
        self.ADD_TIMESTAMP = True
        self.SHOW_PROGRESS = True

        # Создание необходимых директорий
        for directory in [self.INPUT_IMAGES_DIR, self.INPUT_AUDIO_DIR,
                          self.OUTPUT_DIR, self.TEMP_DIR]:
            os.makedirs(directory, exist_ok=True)


# Создание экземпляра конфигурации
config = AppConfig()