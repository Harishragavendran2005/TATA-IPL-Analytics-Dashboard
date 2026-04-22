import json
from django.shortcuts import render
from django.db.models import Q
from .models import Match, PointTable, TeamWin, SeasonRun, TeamWinner

def Home(request):
    return render(request, 'index.html', {
        'title': 'Welcome to IPL Analytics', 
        'content': 'Explore comprehensive statistics, team performance, and historical data from the TATA IPL.'
    })

TEAM_INFO = {
    'CSK': {'name': 'Chennai Super Kings', 'short_name': 'CSK', 'logo': 'images/ipl.logo/CSKoutline.avif', 'color1': '#FFFF3C', 'color2': '#0081E9'},
    'DC': {'name': 'Delhi Capitals', 'short_name': 'DC', 'logo': 'images/ipl.logo/DCoutline.avif', 'color1': '#0078BC', 'color2': '#EF1B23'},
    'GT': {'name': 'Gujarat Titans', 'short_name': 'GT', 'logo': 'images/ipl.logo/GToutline.avif', 'color1': '#1C1C1C', 'color2': '#B19B53'},
    'KKR': {'name': 'Kolkata Knight Riders', 'short_name': 'KKR', 'logo': 'images/ipl.logo/KKRoutline.avif', 'color1': '#3A225D', 'color2': '#B19B53'},
    'LSG': {'name': 'Lucknow Super Giants', 'short_name': 'LSG', 'logo': 'images/ipl.logo/LSGoutline.avif', 'color1': '#801E2E', 'color2': '#E3C193'},
    'MI': {'name': 'Mumbai Indians', 'short_name': 'MI', 'logo': 'images/ipl.logo/MIoutline.avif', 'color1': '#004BA0', 'color2': '#0081E9'},
    'PBKS': {'name': 'Punjab Kings', 'short_name': 'PBKS', 'logo': 'images/ipl.logo/PBKSoutline.avif', 'color1': '#D71920', 'color2': '#E3C193'},
    'RR': {'name': 'Rajasthan Royals', 'short_name': 'RR', 'logo': 'images/ipl.logo/RRoutline.png', 'color1': '#EA1A85', 'color2': '#254AA5'},
    'RCB': {'name': 'Royal Challengers Bengaluru', 'short_name': 'RCB', 'logo': 'images/ipl.logo/RCBoutline.avif', 'color1': '#D11D26', 'color2': '#000000'},
    'SRH': {'name': 'Sunrisers Hyderabad', 'short_name': 'SRH', 'logo': 'images/ipl.logo/SRHoutline.avif', 'color1': '#F7A721', 'color2': '#FF822A'},
}

def Matches(request):
    matches_queryset = Match.objects.all().order_by('match_no')
    matches_data = []
    venues = set()
    
    for m in matches_queryset:
        date_parts = m.date.split('-')
        if len(date_parts) >= 2:
            formatted_date = f"{date_parts[1].upper()}, {m.day.upper()} {date_parts[0]}"
        else:
            formatted_date = m.date

        venues.add(m.venue.strip())

        matches_data.append({
            'match_no': m.match_no,
            'date_display': formatted_date,
            'time': m.time + ' IST',
            'home_team': TEAM_INFO.get(m.home_team, {'name': m.home_team, 'short_name': m.home_team, 'logo': ''}),
            'away_team': TEAM_INFO.get(m.away_team, {'name': m.away_team, 'short_name': m.away_team, 'logo': ''}),
            'venue': m.venue
        })

    teams_list = [{'short_name': k, **v} for k, v in TEAM_INFO.items()]

    return render(request, 'matches.html', {
        'title': 'IPL Matches',
        'matches': matches_data,
        'venues': sorted(list(venues)),
        'teams': sorted(teams_list, key=lambda x: x['name'])
    })

def PointsTable(request):
    points_queryset = PointTable.objects.all().order_by('position')
    points_data = []
    
    for p in points_queryset:
        points_data.append({
            'Position': p.position,
            'Team': p.team,
            'Played': p.played,
            'Won': p.won,
            'Lost': p.lost,
            'No_Result': p.no_result,
            'Net_Run_Rate': p.net_run_rate,
            'For': p.runs_for,
            'Against': p.runs_against,
            'Points': p.points,
            'Recent_Form': p.recent_form
        })

    return render(request, 'points_table.html', {
        'title': 'IPL 2024 Points Table',
        'points_data': points_data
    })

def Teams(request):
    winners_queryset = TeamWinner.objects.all()
    winners_dict = {w.team_short: {'titles': w.total_titles, 'years': w.winning_years} for w in winners_queryset}

    teams_data = [
        {'name': 'Chennai Super Kings', 'short_name': 'CSK', 'logo': 'images/ipl.logo/CSKoutline.avif', 'color1': '#FFFF3C', 'color2': '#0081E9'},
        {'name': 'Delhi Capitals', 'short_name': 'DC', 'logo': 'images/ipl.logo/DCoutline.avif', 'color1': '#0078BC', 'color2': '#EF1B23'},
        {'name': 'Gujarat Titans', 'short_name': 'GT', 'logo': 'images/ipl.logo/GToutline.avif', 'color1': '#1C1C1C', 'color2': '#B19B53'},
        {'name': 'Kolkata Knight Riders', 'short_name': 'KKR', 'logo': 'images/ipl.logo/KKRoutline.avif', 'color1': '#3A225D', 'color2': '#B19B53'},
        {'name': 'Lucknow Super Giants', 'short_name': 'LSG', 'logo': 'images/ipl.logo/LSGoutline.avif', 'color1': '#801E2E', 'color2': '#E3C193'},
        {'name': 'Mumbai Indians', 'short_name': 'MI', 'logo': 'images/ipl.logo/MIoutline.avif', 'color1': '#004BA0', 'color2': '#0081E9'},
        {'name': 'Punjab Kings', 'short_name': 'PBKS', 'logo': 'images/ipl.logo/PBKSoutline.avif', 'color1': '#D71920', 'color2': '#E3C193'},
        {'name': 'Rajasthan Royals', 'short_name': 'RR', 'logo': 'images/ipl.logo/RRoutline.png', 'color1': '#EA1A85', 'color2': '#254AA5'},
        {'name': 'Royal Challengers Bengaluru', 'short_name': 'RCB', 'logo': 'images/ipl.logo/RCBoutline.avif', 'color1': '#D11D26', 'color2': '#000000'},
        {'name': 'Sunrisers Hyderabad', 'short_name': 'SRH', 'logo': 'images/ipl.logo/SRHoutline.avif', 'color1': '#F7A721', 'color2': '#FF822A'},
    ]

    for team in teams_data:
        winner_info = winners_dict.get(team['short_name'], {'titles': 0, 'years': ''})
        team['titles'] = winner_info['titles']
        team['years'] = winner_info['years'].replace(',', ' | ') if winner_info['years'] else ''

    return render(request, 'teams.html', {
        'title': 'IPL Teams',
        'teams': teams_data
    })


def Analytics(request):
    # Wins Chart
    wins_queryset = TeamWin.objects.all()
    wins_data = [{'name': w.team, 'y': w.wins} for w in wins_queryset]

    # Total Runs per Season Chart
    runs_queryset = SeasonRun.objects.all().order_by('year', 'team')
    
    categories = sorted(list(set(runs_queryset.values_list('year', flat=True))))
    teams = sorted(list(set(runs_queryset.values_list('team', flat=True))))
    
    series_dict = {team: [] for team in teams}
    for year in categories:
        for team in teams:
            run_obj = runs_queryset.filter(year=year, team=team).first()
            runs = run_obj.runs if run_obj else 0
            series_dict[team].append(runs)

    runs_series = [{'name': team, 'data': values} for team, values in series_dict.items()]

    drilldown_main_data = []
    drilldown_series_data = []
    for team, values in series_dict.items():
        total_runs = sum(values)
        drilldown_main_data.append({
            'name': team,
            'y': total_runs,
            'drilldown': team
        })
        drilldown_series_data.append({
            'name': team,
            'id': team,
            'data': [[str(categories[i]), values[i]] for i in range(len(categories))]
        })

    return render(request, 'chart.html', {
        'chart_data': json.dumps(wins_data),
        'runs_categories': json.dumps([str(c) for c in categories]),
        'runs_series': json.dumps(runs_series),
        'drilldown_main': json.dumps(drilldown_main_data),
        'drilldown_series': json.dumps(drilldown_series_data)
    })

def Search(request):
    query = request.GET.get('q', '')
    matches_results = []
    teams_results = []
    
    if query:
        # Search matches by team names or venue
        matches_queryset = Match.objects.filter(
            Q(home_team__icontains=query) | 
            Q(away_team__icontains=query) | 
            Q(venue__icontains=query)
        ).order_by('match_no')
        
        for m in matches_queryset:
            date_parts = m.date.split('-')
            formatted_date = f"{date_parts[1].upper()}, {m.day.upper()} {date_parts[0]}" if len(date_parts) >= 2 else m.date

            matches_results.append({
                'match_no': m.match_no,
                'date_display': formatted_date,
                'time': m.time + ' IST',
                'home_team': TEAM_INFO.get(m.home_team, {'name': m.home_team, 'short_name': m.home_team, 'logo': ''}),
                'away_team': TEAM_INFO.get(m.away_team, {'name': m.away_team, 'short_name': m.away_team, 'logo': ''}),
                'venue': m.venue
            })
            
        # Search teams
        for short_name, info in TEAM_INFO.items():
            if query.lower() in info['name'].lower() or query.lower() in short_name.lower():
                teams_results.append(info)

    return render(request, 'search_results.html', {
        'title': 'Search Results',
        'query': query,
        'matches': matches_results,
        'teams': teams_results
    })


