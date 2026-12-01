
import argparse
import json
from pathlib import Path
import sys
import logging

from playlistcli import (
    Playlist,
    MusicPipeline,
    create_genre_filter,
    create_duration_filter,
    create_bpm_filter,
)


def parse_arguments():
    parser = argparse.ArgumentParser(
        description="CLI-утилита для обработки музыкальных плейлистов"
    )

    parser.add_argument("-i", "--input", required=True,
                        help="Путь к входному JSON-файлу")
    parser.add_argument("-o", "--output", default="data/output.json",
                        help="Путь для сохранения результата")
    parser.add_argument("-m", "--mode",
                        choices=["process", "analyze", "stats"],
                        default="process",
                        help="Режим работы программы")
    parser.add_argument("-v", "--verbose", action="store_true",
                        help="Включить подробный вывод")

    parser.add_argument("--genre", type=str,
                        help="Фильтр по жанру")
    parser.add_argument("--max-duration", type=int,
                        help="Максимальная длительность трека")
    parser.add_argument("--bpm-range", type=int, nargs=2,
                        metavar=("MIN", "MAX"),
                        help="Диапазон BPM")

    args = parser.parse_args()

    if args.bpm_range and args.bpm_range[0] > args.bpm_range[1]:
        parser.error("Минимальный BPM не может быть больше максимального")

    if args.max_duration is not None and args.max_duration < 0:
        parser.error("Максимальная длительность не может быть отрицательной")
    
    return args


def main() -> int:
    args = parse_arguments()

    log_path = Path("data/app.log")
    log_path.parent.mkdir(parents=True, exist_ok=True)

    logging.basicConfig(
        filename=log_path,
        filemode="a",
        level=logging.INFO,
        format="%(asctime)s [%(levelname)s] %(message)s",
        encoding="utf-8"
    )

    logging.info("Программа запущена")

    input_path = Path(args.input)

    if not input_path.exists():
        print(f"Ошибка: файл не найден: {input_path}")
        logging.error(f"Файл не найден: {input_path}")
        return 1

    if not input_path.is_file():
        print(f"Ошибка: указанный путь не является файлом: {input_path}")
        logging.error(f"Файл не найден: {input_path}")
        return 1

    is_empty = False

    try:
        with input_path.open("r", encoding="utf-8") as file:
            content = file.read()

        if not content.strip():
            print("Предупреждение: входной файл пуст")
            logging.warning("Входной файл пуст")
            tracks = []
            is_empty = True
        else:
            tracks = json.loads(content)

    except PermissionError:
        print(f"Ошибка: нет доступа к файлу: {input_path}")
        logging.error(f"Нет доступа к файлу: {input_path}")
        return 1

    except json.JSONDecodeError:
        print("Ошибка: файл содержит некорректный JSON")
        logging.error("Некорректный JSON")
        return 3

    if not is_empty:
        if not isinstance(tracks, list):
            logging.error("Корневой элемент JSON не является списком")
            print("Ошибка: JSON должен содержать список треков")
            return 3

        for track in tracks:
            if not isinstance(track, dict):
                print("Ошибка: каждый трек должен быть объектом")
                logging.error("Элемент списка не является объектом")
                return 3

            required_fields = ["title", "artist", "genre", "duration", "bpm"]

            if not all(field in track for field in required_fields):
                print("Ошибка: в треке отсутствуют обязательные поля")
                logging.error("В треке отсутствуют обязательные поля")
                return 3
            if (
                not isinstance(track["title"], str)
                or not isinstance(track["artist"], str)
                or not isinstance(track["genre"], str)
            ):
                print("Ошибка: название, исполнитель и жанр должны быть строками")
                logging.error("Некорректные текстовые поля трека")
                return 3

            if type(track["duration"]) is not int or type(track["bpm"]) is not int:
                print("Ошибка: duration и bpm должны быть целыми числами")
                logging.error("Некорректные числовые поля трека")
                return 3
    if args.mode == "process":
        filters = []

        if args.genre:
            filters.append(create_genre_filter(args.genre))

        if args.max_duration is not None:
            filters.append(create_duration_filter(args.max_duration))

        if args.bpm_range:
            filters.append(
                create_bpm_filter(args.bpm_range[0], args.bpm_range[1])
            )

        pipeline = MusicPipeline(filters)
        result = pipeline.process(tracks)

        output_path = Path(args.output)

        try:
            output_path.parent.mkdir(parents=True, exist_ok=True)

            with output_path.open("w", encoding="utf-8") as file:
                json.dump(result, file, ensure_ascii=False, indent=4)

        except PermissionError:
            print(f"Ошибка: нет доступа для записи: {output_path}")
            logging.error(f"Нет доступа для записи: {output_path}")
            return 2

        logging.info(f"Результат сохранён: {output_path}")

        print(f"Обработано треков: {len(result)}")
        print(f"Результат сохранён: {args.output}")

        if args.verbose:
            print("Применено фильтров:", len(pipeline))
            print("Результат:", result)

    elif args.mode == "analyze":
        playlist = Playlist(tracks)
        print(playlist)

    elif args.mode == "stats":
        print("Всего треков:", len(tracks))

        if tracks:
            average_duration = sum(
                track["duration"] for track in tracks
            ) / len(tracks)

            print("Средняя длительность:", round(average_duration, 2))
    return 0


if __name__ == "__main__":
    sys.exit(main())