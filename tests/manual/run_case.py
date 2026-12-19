"""Ручной стенд: печатает шаги и факты, НЕ определяет статус Passed/Failed."""
import argparse
import json
from pathlib import Path
from projects.src.app import MeetMeApp


def run(case):
    app = MeetMeApp()
    room_code = invite = None
    print(f"\n{case['id']}: {case['title']}\nОжидание: {case['expected']}")
    for i, original in enumerate(case['steps'], 1):
        data = dict(original)
        for k, v in data.items():
            if v == '$code':
                data[k] = room_code
            elif v == '$invite':
                data[k] = invite
        if data['action'] != 'create' and room_code:
            data.setdefault('room_code', room_code)
        print(f"{i}. {json.dumps(data, ensure_ascii=False)}")
        try:
            result = app.execute(data)
            if data['action'] == 'create':
                room_code, invite = result['room_code'], result['invite_link']
            print('   Факт:', json.dumps(result, ensure_ascii=False))
        except (ValueError, ConnectionError) as error:
            print('   Факт: ошибка:', error)
    if room_code:
        print('Состав и состояние:', json.dumps(app.room(room_code), ensure_ascii=False))


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('case_id', nargs='?', default='all')
    args = p.parse_args()
    cases = [case for f in sorted(Path(__file__).parent.glob('TC-*.json')) for case in json.loads(f.read_text(encoding='utf-8'))]
    selected = [c for c in cases if args.case_id in ('all', c['id'])]
    if not selected:
        p.error('Неизвестный TC')
    for case in selected:
        run(case)


if __name__ == '__main__':
    main()
