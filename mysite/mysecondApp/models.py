from django.db import models

class Match(models.Model):
    match_no = models.IntegerField()
    date = models.CharField(max_length=20)
    day = models.CharField(max_length=10)
    time = models.CharField(max_length=20)
    home_team = models.CharField(max_length=100)
    away_team = models.CharField(max_length=100)
    venue = models.CharField(max_length=100)

    def __str__(self):
        return f"Match {self.match_no}: {self.home_team} vs {self.away_team}"

class PointTable(models.Model):
    position = models.IntegerField()
    team = models.CharField(max_length=100)
    played = models.IntegerField()
    won = models.IntegerField()
    lost = models.IntegerField()
    no_result = models.IntegerField()
    net_run_rate = models.CharField(max_length=20)
    runs_for = models.CharField(max_length=50) 
    runs_against = models.CharField(max_length=50)
    points = models.IntegerField()
    recent_form = models.CharField(max_length=100)

    def __str__(self):
        return self.team

class TeamWin(models.Model):
    team = models.CharField(max_length=100)
    wins = models.IntegerField()

    def __str__(self):
        return self.team

class SeasonRun(models.Model):
    year = models.IntegerField()
    team = models.CharField(max_length=100)
    runs = models.IntegerField()

    def __str__(self):
        return f"{self.year} - {self.team}"

class TeamWinner(models.Model):
    team_short = models.CharField(max_length=50)
    total_titles = models.IntegerField()
    winning_years = models.CharField(max_length=200)

    def __str__(self):
        return f"{self.team_short} ({self.total_titles})"
