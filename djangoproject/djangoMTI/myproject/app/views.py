from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import JsonResponse
from django.db.models import Q
import json
from .models import MedicalTip, FoodSubstitution

CATEGORIES = ["Semua", "Gaya Hidup", "Nutrisi", "Kebugaran", "Mental", "Pencegahan", "Kebersihan", "Dermatologi"]


def get_trending(tips, top=3):
    return sorted(tips, key=lambda t: t.views * 0.6 + t.likes * 0.4, reverse=True)[:top]


def search_tips(tips, query):
    q = query.lower().strip()
    if not q:
        return tips
    results = []
    for tip in tips:
        score = 0
        if q in tip.title.lower():    score += 3
        if q in tip.tag.lower():      score += 2
        if q in tip.category.lower(): score += 2
        if q in tip.excerpt.lower():  score += 1
        if q in tip.content.lower():  score += 1
        if score > 0:
            results.append((score, tip))
    results.sort(key=lambda x: x[0], reverse=True)
    return [tip for _, tip in results]


# ============================================================
#  LOGIN
# ============================================================
def login_view(request):
    if request.user.is_authenticated:
        return redirect('home')
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        if user:
            login(request, user)
            return redirect('home')
        else:
            messages.error(request, 'Username atau password salah.')
    return render(request, 'login.html')


# ============================================================
#  REGISTER
# ============================================================
def register_view(request):
    if request.user.is_authenticated:
        return redirect('home')
    if request.method == 'POST':
        username   = request.POST.get('username', '').strip()
        email      = request.POST.get('email', '').strip()
        password1  = request.POST.get('password1', '')
        password2  = request.POST.get('password2', '')

        # Validasi
        if not username or not password1:
            messages.error(request, 'Username dan password wajib diisi.')
            return render(request, 'register.html')

        if len(username) < 3:
            messages.error(request, 'Username minimal 3 karakter.')
            return render(request, 'register.html')

        if len(password1) < 6:
            messages.error(request, 'Password minimal 6 karakter.')
            return render(request, 'register.html')

        if password1 != password2:
            messages.error(request, 'Password dan konfirmasi password tidak cocok.')
            return render(request, 'register.html')

        if User.objects.filter(username=username).exists():
            messages.error(request, f'Username "{username}" sudah digunakan.')
            return render(request, 'register.html')

        if email and User.objects.filter(email=email).exists():
            messages.error(request, 'Email sudah terdaftar.')
            return render(request, 'register.html')

        # Simpan user ke database
        user = User.objects.create_user(
            username=username,
            email=email,
            password=password1
        )
        user.save()

        # Auto login setelah register
        login(request, user)
        messages.success(request, f'Akun berhasil dibuat! Selamat datang, {username}!')
        return redirect('home')

    return render(request, 'register.html')


# ============================================================
#  LOGOUT
# ============================================================
def logout_view(request):
    logout(request)
    return redirect('login')


# ============================================================
#  HOME
# ============================================================
@login_required(login_url='login')
def home(request):
    query    = request.GET.get('q', '')
    category = request.GET.get('category', 'Semua')

    all_tips = list(MedicalTip.objects.filter(is_active=True))
    tips = list(all_tips)

    if category and category != 'Semua':
        tips = [t for t in tips if t.category == category]
    if query:
        tips = search_tips(tips, query)

    trending_tips = get_trending(all_tips)

    def tip_to_dict(t):
        return {
            'id':      t.id,
            'title':   t.title,
            'icon':    t.icon,
            'tag':     t.tag,
            'date':    t.date.strftime('%d %B %Y') if t.date else '',
            'content': t.content,
            'views':   t.views,
            'likes':   t.likes,
            'source':  t.source,
            'link':    t.link,
        }

    return render(request, 'home.html', {
        'tips':              tips,
        'categories':        CATEGORIES,
        'selected_category': category,
        'query':             query,
        'total':             len(tips),
        'trending_tips':     trending_tips,
        'tips_json':         json.dumps([tip_to_dict(t) for t in all_tips]),
    })


# ============================================================
#  FOOD SUBSTITUTE FINDER
# ============================================================
@login_required(login_url='login')
def food_substitute_page(request):
    all_foods = FoodSubstitution.objects.filter(is_active=True).values_list('food_name', flat=True).distinct()
    return render(request, 'food_substitute.html', {
        'all_foods': list(all_foods),
    })


@login_required(login_url='login')
def food_substitute_search(request):
    query = request.GET.get('q', '').strip()
    if not query:
        return JsonResponse({'results': [], 'query': '', 'related_tips': []})

    substitutions = FoodSubstitution.objects.filter(
        Q(food_name__icontains=query) | Q(healthy_alternative__icontains=query),
        is_active=True
    )

    results = []
    all_related_tags = set()

    for sub in substitutions:
        results.append({
            'food_name':           sub.food_name,
            'food_icon':           sub.food_icon,
            'healthy_alternative': sub.healthy_alternative,
            'alternative_icon':    sub.alternative_icon,
            'benefit_tag':         sub.benefit_tag,
            'benefit_label':       sub.get_benefit_label(),
            'description':         sub.description,
            'calorie_diff':        sub.calorie_diff,
        })
        if sub.related_tags:
            for tag in sub.related_tags.split(','):
                all_related_tags.add(tag.strip())

    related_tips = []
    if all_related_tags:
        for tip in MedicalTip.objects.filter(is_active=True):
            for tag in all_related_tags:
                if tag.lower() in tip.tag.lower() or tag.lower() in tip.category.lower() or tag.lower() in tip.title.lower():
                    related_tips.append({
                        'id':      tip.id,
                        'title':   tip.title,
                        'icon':    tip.icon,
                        'tag':     tip.tag,
                        'excerpt': tip.excerpt,
                        'link':    tip.link,
                        'source':  tip.source,
                    })
                    break

    return JsonResponse({
        'query':        query,
        'results':      results,
        'related_tips': related_tips[:4],
        'total':        len(results),
    })


@login_required(login_url='login')
def food_substitute_all(request):
    foods = FoodSubstitution.objects.filter(is_active=True).values(
        'food_name', 'food_icon', 'healthy_alternative', 'alternative_icon', 'benefit_tag'
    ).distinct()
    return JsonResponse({'foods': list(foods)})