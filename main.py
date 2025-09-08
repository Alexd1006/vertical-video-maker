#!/usr/bin/env python3
"""
Vertical Video Maker - Консольная версия
"""
import argparse
import sys
import os
from datetime import datetime

from config import config, BackgroundType
from video_creator import VideoCreator
from utils import validate_paths, clean_temp_directory


def main():
    parser = argparse.ArgumentParser(
        description='Vertical Video Maker - Создание вертикальных видео из изображений и аудио',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog='''
Примеры использования:
  python main.py --images ./input/images --audio ./input/audio/music.mp3
  python main.py --duration 3 --background blur
  python main.py --output my_video.mp4 --fps 60
        '''
    )

    # Основные параметры
    parser.add_argument('--images', '-i',
                        help='Директория с изображениями или список файлов',
                        default=config.INPUT_IMAGES_DIR)
    parser.add_argument('--audio', '-a',
                        help='Аудиофайл или директория с аудио',
                        default=config.INPUT_AUDIO_DIR)
    parser.add_argument('--output', '-o',
                        help='Выходной файл видео',
                        default=None)

    # Настройки видео
    parser.add_argument('--duration', '-d', type=float,
                        help='Длительность каждого изображения в секундах',
                        default=config.IMAGE_DURATION)
    parser.add_argument('--transition', '-t', type=float,
                        help='Длительность переходов в секундах',
                        default=config.TRANSITION_DURATION)
    parser.add_argument('--fps', type=int,
                        help='Частота кадров видео',
                        default=config.VIDEO_FPS)

    # Настройки фона
    parser.add_argument('--background', '-b',
                        choices=['black', 'white', 'blur', 'color'],
                        help='Тип фона для изображений',
                        default=config.BACKGROUND_TYPE.value)
    parser.add_argument('--color', '-c',
                        help='Цвет фона в формате RGB (например: 255,0,0)',
                        default=None)

    # Настройки аудио
    parser.add_argument('--no-loop', action='store_true',
                        help='Не зацикливать аудио если оно короче видео')
    parser.add_argument('--fade', type=float,
                        help='Длительность fade эффектов аудио',
                        default=config.AUDIO_FADE_DURATION)

    # Дополнительные опции
    parser.add_argument('--no-progress', action='store_true',
                        help='Не показывать прогресс-бар')
    parser.add_argument('--clean', action='store_true',
                        help='Очистить временные файлы перед запуском')

    args = parser.parse_args()

    # Обновляем конфигурацию из аргументов
    config.IMAGE_DURATION = args.duration
    config.TRANSITION_DURATION = args.transition
    config.VIDEO_FPS = args.fps

    # Преобразуем строку в BackgroundType enum
    for bg_type in BackgroundType:
        if bg_type.value == args.background:
            config.BACKGROUND_TYPE = bg_type
            break

    config.AUDIO_LOOP = not args.no_loop
    config.AUDIO_FADE_DURATION = args.fade
    config.SHOW_PROGRESS = not args.no_progress

    if args.color:
        try:
            color = tuple(map(int, args.color.split(',')))
            if len(color) == 3 and all(0 <= c <= 255 for c in color):
                config.BACKGROUND_COLOR = color
            else:
                print("Ошибка: Цвет должен быть в формате R,G,B (0-255)")
                return 1
        except ValueError:
            print("Ошибка: Неверный формат цвета. Используйте R,G,B")
            return 1

    # Проверяем и создаем необходимые директории
    validate_paths()

    # Очищаем временные файлы если нужно
    if args.clean:
        clean_temp_directory()

    try:
        # Создаем видео
        creator = VideoCreator()

        # Определяем пути к изображениям и аудио
        images_path = args.images
        audio_path = args.audio

        # Если передан файл вместо директории
        if os.path.isfile(images_path):
            images = [images_path]
        else:
            images = None
            config.INPUT_IMAGES_DIR = images_path

        if os.path.isfile(audio_path):
            audio = audio_path
        else:
            audio = None
            config.INPUT_AUDIO_DIR = audio_path

        print("Начинаем создание вертикального видео...")
        print(f"Разрешение: {config.VIDEO_WIDTH}x{config.VIDEO_HEIGHT}")
        print(f"Длительность изображения: {config.IMAGE_DURATION}с")
        print(f"Тип фона: {config.BACKGROUND_TYPE.value}")

        output_path = creator.create_video(args.output, images, audio)

        print(f"\n✅ Видео успешно создано: {output_path}")
        print(f"📁 Размер файла: {os.path.getsize(output_path) / (1024 * 1024):.1f} MB")

        return 0

    except Exception as e:
        print(f"❌ Ошибка при создании видео: {e}")
        return 1
    finally:
        # Всегда очищаем временные файлы
        clean_temp_directory()


if __name__ == "__main__":
    sys.exit(main())