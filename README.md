# Vertical Video Maker 🎬

Профессиональное приложение для создания вертикальных видеороликов (1080x1920) из изображений и аудиофайлов. Идеально подходит для социальных сетей: Reels, Shorts, Stories, TikTok.

![Python](https://img.shields.io/badge/Python-3.10%2B-blue)
![License](https://img.shields.io/badge/License-MIT-green)
![Platform](https://img.shields.io/badge/Platform-Windows%20%7C%20Linux%20%7C%20MacOS-lightgrey)

## ✨ Возможности

- 📷 **Автоматическая обработка изображений** под вертикальный формат 9:16
- 🎵 **Добавление фоновой музыки** с автоматической синхронизацией
- 🎨 **Гибкие настройки фона**: черный, белый, размытие, кастомный цвет
- ⚡ **Плавные переходы** между изображениями
- 📊 **Интуитивный интерфейс** (GUI и CLI версии)
- 🖥️ **Кросс-платформенность** - работает на Windows, Linux, macOS
- ⚙️ **Гибкая конфигурация** длительности, FPS, кодеков

## 📦 Установка

### Требования
- Python 3.10 или выше
- FFmpeg (устанавливается автоматически через MoviePy)

### Установка из исходного кода

1. **Клонируйте репозиторий:**
```bash
git clone https://github.com/your-username/vertical-video-maker.git
cd vertical-video-maker
```

2. **Создайте виртуальное окружение:**
```bash
python -m venv venv
source venv/bin/activate  # Linux/MacOS
# или
venv\Scripts\activate     # Windows
```

3. **Установите зависимости:**
```bash
pip install -r requirements.txt
```

4. **Подготовьте файлы:**
   - Поместите изображения в `input/images/`
   - Поместите аудиофайлы в `input/audio/`

## 🚀 Использование

### Графический интерфейс (GUI)

```bash
python gui_app.py
```

**Инструкция:**
1. Выберите папку с изображениями
2. Укажите аудиофайл или папку с музыкой
3. Настройте параметры видео
4. Нажмите "Создать видео"

### Командная строка (CLI)

```bash
# Базовое использование
python main.py

# С указанием путей
python main.py --images ./my_images --audio ./music/song.mp3 --output result.mp4

# С настройками
python main.py --duration 3 --transition 0.7 --background blur --fps 60

# Помощь по параметрам
python main.py --help
```

## ⚙️ Параметры конфигурации

### Основные параметры:
- `--duration`: Длительность каждого изображения (секунды)
- `--transition`: Длительность переходов (секунды)  
- `--background`: Тип фона (`black`, `white`, `blur`, `color`)
- `--fps`: Частота кадров видео (24-60)
- `--no-loop`: Не зацикливать короткое аудио
- `--color`: Цвет фона в формате RGB (например: `255,0,0`)

### Типы фона:
- `black` - Чёрный фон
- `white` - Белый фон
- `blur` - Размытое изображение как фон
- `color` - Пользовательский цвет

## 📁 Поддерживаемые форматы

### Входные форматы:
- **Изображения**: JPG, JPEG, PNG
- **Аудио**: MP3, WAV, M4A

### Выходные форматы:
- **Видео**: MP4 (H.264 + AAC)

## 🏗️ Структура проекта

```
vertical-video-maker/
├── main.py                 # CLI интерфейс
├── gui_app.py             # Графический интерфейс
├── config.py              # Конфигурация приложения
├── requirements.txt       # Зависимости Python
├── README.md             # Документация
├── video_creator.py      # Основная логика создания видео
├── image_processor.py    # Обработка изображений
├── audio_processor.py    # Обработка аудио
├── utils.py              # Вспомогательные функции
├── input/                # Папка для входных файлов
│   ├── images/          # 📷 Изображения
│   └── audio/           # 🎵 Аудиофайлы
├── output/              # 📹 Готовые видеофайлы
└── temp/                # 🗑️ Временные файлы
```

## 🎯 Примеры использования

### Для маркетологов:
```bash
# Создание рекламного ролика из постеров
python main.py --images ./ads/posters --audio ./music/ad_music.mp3 --background white
```

### Для контент-мейкеров:
```bash
# Создание контента для TikTok с размытым фоном
python main.py --images ./content/photos --audio ./music/trending_song.mp3 --background blur --duration 3
```

### Для фотографов:
```bash
# Презентация портфолио с кастомным цветом фона
python main.py --images ./portfolio --audio ./music/background.mp3 --background color --color 34,45,56
```

## 🔧 Особенности реализации

- 🎯 **Профессиональное качество**: Использование MoviePy для профессиональной обработки видео
- ⚡ **Оптимизация**: Эффективная работа с большими файлами
- 🎨 **Гибкость**: Множество настроек и параметров
- 📱 **Социальные сети**: Оптимизировано для Reels, Shorts, Stories
- 🔧 **Масштабируемость**: Легко расширяется под будущие потребности

## 🐛 Решение проблем

### Частые вопросы:

1. **Ошибка FFmpeg**:
   ```bash
   # Установите FFmpeg вручную
   # Windows: https://ffmpeg.org/download.html
   # Linux: sudo apt install ffmpeg
   # MacOS: brew install ffmpeg
   ```

2. **Нехватка памяти**:
   ```python
   # В config.py уменьшите качество:
   config.VIDEO_BITRATE = '5000k'
   config.VIDEO_PRESET = 'fast'
   ```

3. **Длинная обработка**:
   ```python
   # Уменьшите разрешение или FPS
   config.VIDEO_WIDTH = 720
   config.VIDEO_HEIGHT = 1280  
   config.VIDEO_FPS = 24
   ```

## 📊 Производительность

- Обработка 10 изображений: ~1-2 минуты
- Использование памяти: ~500MB-1GB
- Размер выходного файла: ~10-50MB на минуту видео

## 🤝 Участие в разработке

Мы приветствуем вклад в развитие проекта! 

1. Форкните репозиторий
2. Создайте feature branch: `git checkout -b feature/amazing-feature`
3. Сделайте commit: `git commit -m 'Add amazing feature'`
4. Запушите branch: `git push origin feature/amazing-feature`
5. Откройте Pull Request

### Планы по развитию:
- [ ] Веб-интерфейс через Flask/FastAPI
- [ ] Поддержка видеофрагментов
- [ ] Наложение текста и субтитров
- [ ] AI-оптимизация изображений
- [ ] Интеграция с облачными хранилищами

## 📄 Лицензия

Этот проект распространяется под лицензией MIT. Смотрите файл [LICENSE](LICENSE) для подробностей.

## 👥 Авторы

- **SocialLift Studio** - [https://github.com/sociallift-studio](https://github.com/sociallift-studio)

## 📞 Поддержка

По вопросам и предложениям:
- Email: support@sociallift.studio
- Issues: [GitHub Issues](https://github.com/your-username/vertical-video-maker/issues)
- Discord: [Наш сервер](https://discord.gg/your-invite-link)

---

**Vertical Video Maker** - сделайте ваш контент вирусным! 🚀

*Приложение готово для использования в production-среде и может быть легко интегрировано в веб-приложение через Flask/FastAPI!*