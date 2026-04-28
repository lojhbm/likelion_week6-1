# games/views.py

import csv
import os
import datetime

from django.conf import settings
from django.shortcuts import render, redirect

from .models import SetLog
from .forms import SetLogForm
from django.utils import timezone

# 경기 리스트
def game_list(request):
    games = []

    file_path = os.path.join(settings.BASE_DIR, 'games', 'data', 'kbo_2026.csv')

    selected_date = request.GET.get('date')
    if not selected_date:
        selected_date = timezone.localdate().strftime("%Y-%m-%d")

    today = timezone.localdate()

    date_set = set()

    with open(file_path, newline='', encoding='utf-8-sig') as f:
        reader = csv.DictReader(f)

        for row in reader:
            game_date = row['날짜'].strip()
            date_set.add(game_date)

            if game_date != selected_date:
                continue

            game_date_obj = datetime.datetime.strptime(game_date, "%Y-%m-%d").date()

            # 상태
            is_past = game_date_obj < today
            is_today = game_date_obj == today
            is_future = game_date_obj > today

            games.append({
                "id": row["id"],
                "date": game_date,
                "time": row["시간"],
                "away": row["어웨이"],
                "home": row["홈"],
                "stadium": row["구장"],
                "is_today": is_today,
                "is_past": is_past,
                "is_future": is_future,
            })

    date_list = sorted(list(date_set))

    return render(request, 'games/game_list.html', {
        'games': games,
        'dates': date_list,   
        'selected_date': selected_date
    })


# 셋로그 페이지
def setlog_view(request, game_id):
    logs = SetLog.objects.filter(game_id=game_id).order_by("inning")

    file_path = os.path.join(settings.BASE_DIR, 'games', 'data', 'kbo_2026.csv')

    game_date = None
    game_time = None

    with open(file_path, newline='', encoding='utf-8-sig') as f:
        reader = csv.DictReader(f)

        for row in reader:
            if row["id"] == game_id:
                game_date = datetime.datetime.strptime(row["날짜"], "%Y-%m-%d").date()
                game_time = datetime.datetime.strptime(row["시간"], "%H:%M").time()
                break

    if not game_date:
        return redirect("games:game_list")

    today = timezone.localdate()

    # 상태
    if game_date < today:
        status = "past"
    elif game_date == today:
        status = "today"
    else:
        status = "future"

    # 현재 이닝 계산 (오늘만)
    current_inning = None

    if status == "today":
        game_start = datetime.datetime.combine(game_date, game_time)
        now = datetime.datetime.now()

        diff_minutes = int((now - game_start).total_seconds() / 60)

        if diff_minutes > 0:
            current_inning = diff_minutes // 15 + 1
        else:
            current_inning = 0

    return render(request, "games/setlog.html", {
        "logs": logs,
        "game_id": game_id,
        "status": status,
        "current_inning": current_inning
    })


# 셋로그 작성
def create_setlog(request, game_id, inning):
    file_path = os.path.join(settings.BASE_DIR, 'games', 'data', 'kbo_2026.csv')

    game_date = None
    game_time = None

    with open(file_path, newline='', encoding='utf-8-sig') as f:
        reader = csv.DictReader(f)

        for row in reader:
            if row["id"] == game_id:
                game_date = datetime.datetime.strptime(row["날짜"], "%Y-%m-%d").date()
                game_time = datetime.datetime.strptime(row["시간"], "%H:%M").time()
                break

    if not game_date:
        return redirect("games:game_list")

    today = timezone.localdate()

    # 오늘 경기만 가능
    if game_date != today:
        return redirect("games:setlog", game_id=game_id)

    # 현재 이닝 계산
    game_start = datetime.datetime.combine(game_date, game_time)
    now = datetime.datetime.now()

    diff_minutes = int((now - game_start).total_seconds() / 60)

    current_inning = diff_minutes // 15 + 1 if diff_minutes > 0 else 0

    # 이닝 제한
    if inning != current_inning:
        return redirect("games:setlog", game_id=game_id)

    if request.method == "POST" or request.method == 'FILES':
        form = SetLogForm(request.POST,  request.FILES)

        if form.is_valid():
            obj = form.save(commit=False)
            obj.game_id = game_id
            obj.inning = inning
            obj.save()

            return redirect("games:setlog", game_id=game_id)

    else:
        form = SetLogForm()

    return render(request, "games/write.html", {
        "form": form,
        "inning": inning
    })