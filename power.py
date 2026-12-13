import argparse
import csv
import json
import statistics
import time
import psutil


def estimate(rows):
    segment = []
    for t, charge, ac in rows:
        if not 0 <= charge <= 100:
            raise ValueError('Invalid charge')
        if ac or (segment and (t <= segment[-1][0] or charge > segment[-1][1])):
            segment.clear()
        if not ac:
            segment.append((t, charge))
    if len(segment) < 3 or segment[-1][0]-segment[0][0] < 300:
        return {'status': 'collect at least five minutes unplugged'}
    rates = [(a-b)*3600/(end-start) for i, (start,a) in enumerate(segment)
             for end,b in segment[i+1:] if end-start >= 120]
    rate = statistics.median(rates)
    if rate <= 0:
        return {'status': 'insufficient discharge'}
    return dict(points_per_hour=round(rate, 2), hours_left=round(segment[-1][1]/rate, 2),
                suggestion='Defer background work' if rate > 15 else 'Maintain current workload')


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--live', type=int, help='number of one-minute readings')
    args = parser.parse_args()
    if args.live:
        rows = []
        with open('battery.csv', 'w', newline='') as f:
            for i in range(args.live):
                if i:
                    time.sleep(60)
                b = psutil.sensors_battery()
                if b is None or b.power_plugged is None:
                    raise SystemExit('Battery unavailable')
                rows.append((time.time(), b.percent, int(b.power_plugged)))
                csv.writer(f).writerow(rows[-1])
                f.flush()
    else:
        with open('example.csv') as f:
            rows = [(float(t), float(b), int(ac)) for t,b,ac in csv.reader(f)]
    print(json.dumps(estimate(rows), indent=2))
