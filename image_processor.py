from PIL import Image, ImageFilter
import os
from config import config, BackgroundType
from utils import get_supported_files


class ImageProcessor:
    def __init__(self):
        self.processed_images = []

    def process_single_image(self, image_path: str, output_path: str = None) -> str:
        """
        Обрабатывает одно изображение для вертикального формата
        """
        try:
            with Image.open(image_path) as img:
                # Конвертируем в RGB если нужно
                if img.mode != 'RGB':
                    img = img.convert('RGB')

                # Создаем фон
                background = self._create_background(img)

                # Масштабируем и центрируем изображение
                processed_img = self._fit_image_to_background(img, background)

                # Сохраняем результат
                if output_path is None:
                    output_path = os.path.join(
                        config.TEMP_DIR,
                        f"processed_{os.path.basename(image_path)}"
                    )

                processed_img.save(output_path, quality=95)
                return output_path

        except Exception as e:
            print(f"Ошибка обработки изображения {image_path}: {e}")
            return None

    def _create_background(self, original_img):
        """
        Создает фон согласно настройкам
        """
        if config.BACKGROUND_TYPE == BackgroundType.BLUR:
            # Создаем размытый фон из оригинального изображения
            blurred = original_img.copy()
            blurred = blurred.resize(
                (config.VIDEO_WIDTH // 8, config.VIDEO_HEIGHT // 8),
                Image.LANCZOS
            )
            blurred = blurred.filter(ImageFilter.GaussianBlur(10))
            blurred = blurred.resize(
                (config.VIDEO_WIDTH, config.VIDEO_HEIGHT),
                Image.LANCZOS
            )
            return blurred

        else:
            # Создаем одноцветный фон
            if config.BACKGROUND_TYPE == BackgroundType.BLACK:
                color = (0, 0, 0)
            elif config.BACKGROUND_TYPE == BackgroundType.WHITE:
                color = (255, 255, 255)
            else:  # COLOR или любой другой тип
                color = config.BACKGROUND_COLOR

            return Image.new('RGB', (config.VIDEO_WIDTH, config.VIDEO_HEIGHT), color)

    def _fit_image_to_background(self, img, background):
        """
        Размещает изображение на фоне с сохранением пропорций
        """
        # Сохраняем соотношение сторон
        img_ratio = img.width / img.height
        target_ratio = config.VIDEO_WIDTH / config.VIDEO_HEIGHT

        if img_ratio > target_ratio:
            # Масштабируем по ширине
            new_width = config.VIDEO_WIDTH
            new_height = int(new_width / img_ratio)
        else:
            # Масштабируем по высоте
            new_height = config.VIDEO_HEIGHT
            new_width = int(new_height * img_ratio)

        # Масштабируем изображение
        img = img.resize((new_width, new_height), Image.LANCZOS)

        # Создаем final image с фоном
        final_img = background.copy()

        # Позиционируем изображение по центру
        x = (config.VIDEO_WIDTH - new_width) // 2
        y = (config.VIDEO_HEIGHT - new_height) // 2

        final_img.paste(img, (x, y))
        return final_img

    def process_all_images(self, input_dir: str = None) -> list:
        """
        Обрабатывает все изображения в директории
        """
        if input_dir is None:
            input_dir = config.INPUT_IMAGES_DIR

        image_files = get_supported_files(input_dir, config.SUPPORTED_IMAGE_FORMATS)

        if not image_files:
            raise ValueError("Не найдены изображения в указанной директории")

        self.processed_images = []

        for i, image_path in enumerate(image_files):
            output_path = os.path.join(
                config.TEMP_DIR,
                f"processed_{i:03d}.jpg"
            )

            processed_path = self.process_single_image(image_path, output_path)
            if processed_path:
                self.processed_images.append(processed_path)

        return self.processed_images

    def debug_background_color(self):
        """Функция для отладки цвета фона"""
        print(f"Текущий тип фона: {config.BACKGROUND_TYPE}")
        print(f"Текущий цвет фона: {config.BACKGROUND_COLOR}")

        # Создаем тестовое изображение для проверки
        test_bg = self._create_background(Image.new('RGB', (100, 100), (255, 0, 0)))
        print(f"Размер тестового фона: {test_bg.size}")
        print(f"Цвет пикселя (0,0): {test_bg.getpixel((0, 0))}")