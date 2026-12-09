Playlist CLI

5 вариант для ЛР№8 - Closure_5

1. Описание.

Platlist CLI - это консольная программа для обработки музыкальных плейлистов.

2. Возможности.

1)Фильтрация треков по жанру.
2)Ограничение максимальной длительности.
3)Фильтрация по диапазону BPM.
4)Анализ содержимого плейлиста.
5)Подчет статистики.
6)Запись результатов в json файл .
7)ведение журнала работы программы.

3. Структура.

playlist-cli/
├── data/
│   └── input.json
├── src/playlistcli/
│   ├── analyzers/
│   ├── decorators/
│   ├── factories/
│   └── pipeline/
├── tests/
├── main.py
├── README.md
├── requirements.txt
└── LICENSE

4. Установка.

Требуется Python 3.10 или новее.

Установка дополнительных python библиотек не требуется.

Клонируете репозиторий и переходите в его папку:
    git clone https://github.com/zhamshidk/playlist-cli
    cd playlist-cli

5. Примеры запуска.

Обработка плейлиста:

python main.py -i data/input.json

Фильтрация по жанру и длительности:

python main.py -i data/input.json --genre Rock --max-duration 300

Фильтрация по диапазону BPM:

python main.py -i data/input.json --bpm-range 100 150

Просмотр содержимого плейлиста:

python main.py -i data/input.json --mode analyze

Получение статистики:

python main.py -i data/input.json --mode stats

Подробный вывод с отладочными сообщениями:

python main.py -i data/input.json --verbose

6. Формат входных данных.

Программа принемает json файл со списком треков.

Пример:

[
    {
        "title": "Night Drive",
        "artist": "Artist One",
        "genre": "Rock",
        "duration": 240,
        "bpm": 120
    }
]

Каждый трек должен содержать поля title, artist, genre, duration и bpm.

7. Аргументы командной строки.

-i, --input  :  путь к входному json;
-o, --output :  путь для сохранения реззультата;
-m, --mode   :  режим работы: process, analyze или stats;
-v, --verbose : подробный вывод;
--genre      :  фильтр по жанру;
--max-duration : максимальная длительность трека;
--bpm-range MIN MAX  :  диапазон bpm.

8. Запуск тестов.

Для запуска всех тестов:
    python -m unittest discover -s tests -v

9. Обработка ошибок.

Программа проверяет наличие входного json, его корректность и структуру данных.

Для отслеживания работы программы используется модуль логирования. Сообщения выводятся в консоль и записываются в файл data/app.log.

Коды зваршения:

0 - успешное выполнение
1 - выходной файл не найден
2 - ошибка записи результата
3 - некорректный json или данные

Автор: Курбанов Жамшид
Группа: ИТ-1
GitHub: https://github.com/zhamshidk/playlist-cli