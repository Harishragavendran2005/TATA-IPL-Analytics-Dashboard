import os
import csv
import django

# Setup Django environment
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'mysite.settings')
django.setup()

from mysecondApp.models import Match, PointTable, TeamWin, SeasonRun, TeamWinner

def import_matches():
    csv_path = 'ipl_2026_full_schedule.csv'
    if not os.path.exists(csv_path):
        print(f"Skipping {csv_path}, file not found.")
        return
    Match.objects.all().delete()
    with open(csv_path, newline='', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for row in reader:
            Match.objects.create(
                match_no=int(row['MatchNo']),
                date=row['Date'],
                day=row['Day'],
                time=row['Time'],
                home_team=row['HomeTeam'],
                away_team=row['AwayTeam'],
                venue=row['Venue']
            )
    print(f"Imported {Match.objects.count()} matches.")

def import_points():
    csv_path = 'ipl_points_table.csv'
    if not os.path.exists(csv_path):
        print(f"Skipping {csv_path}, file not found.")
        return
    PointTable.objects.all().delete()
    with open(csv_path, newline='', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for row in reader:
            PointTable.objects.create(
                position=int(row['Position']),
                team=row['Team'],
                played=int(row['Played']),
                won=int(row['Won']),
                lost=int(row['Lost']),
                no_result=int(row['No Result']),
                net_run_rate=row['Net Run Rate'],
                runs_for=row['For'],
                runs_against=row['Against'],
                points=int(row['Points']),
                recent_form=row['Recent Form']
            )
    print(f"Imported {PointTable.objects.count()} point table rows.")

def import_wins():
    csv_path = 'ipl_wins.csv'
    if not os.path.exists(csv_path):
        print(f"Skipping {csv_path}, file not found.")
        return
    TeamWin.objects.all().delete()
    with open(csv_path, newline='', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for row in reader:
            TeamWin.objects.create(
                team=row['Team'],
                wins=int(row['Wins'])
            )
    print(f"Imported {TeamWin.objects.count()} team win records.")

def import_season_runs():
    csv_path = 'ipl_total_runs_per_season.csv'
    if not os.path.exists(csv_path):
        print(f"Skipping {csv_path}, file not found.")
        return
    SeasonRun.objects.all().delete()
    with open(csv_path, newline='', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for row in reader:
            year = int(row['Year'])
            for team, runs in row.items():
                if team == 'Year': continue
                if runs: # some might be empty
                    SeasonRun.objects.create(
                        year=year,
                        team=team,
                        runs=int(runs)
                    )
    print(f"Imported {SeasonRun.objects.count()} season run records.")

def import_winners():
    csv_path = 'ipl_team_winners.csv'
    if not os.path.exists(csv_path):
        print(f"Skipping {csv_path}, file not found.")
        return
    TeamWinner.objects.all().delete()
    with open(csv_path, newline='', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for row in reader:
            TeamWinner.objects.create(
                team_short=row['Team'],
                total_titles=int(row['Total_Titles']),
                winning_years=row['Winning_Years']
            )
    print(f"Imported {TeamWinner.objects.count()} team winner records.")

if __name__ == '__main__':
    print("Starting data import...")
    import_matches()
    import_points()
    import_wins()
    import_season_runs()
    import_winners()
    print("Import complete.")
