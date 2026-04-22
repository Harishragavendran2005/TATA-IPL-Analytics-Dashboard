from django.contrib import admin
from .models import Match, PointTable, TeamWin, SeasonRun

admin.site.register(Match)
admin.site.register(PointTable)
admin.site.register(TeamWin)
admin.site.register(SeasonRun)

