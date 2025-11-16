from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, authenticate
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from django.contrib import messages
from django.db.models import Q, Count
from django.http import HttpResponse
from django.conf import settings
from datetime import datetime
from .models import Diary
from .forms import DiaryForm
import os

try:
    from xhtml2pdf import pisa
    HAS_PDF = True
except ImportError:  # pragma: no cover - 環境によっては未インストールの場合あり
    HAS_PDF = False


def register(request):
    """ユーザー登録"""
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password1')
            user = authenticate(username=username, password=password)
            if user:
                login(request, user)
                messages.success(request, '登録が完了しました。')
                return redirect('diary_list')
    else:
        form = UserCreationForm()
    return render(request, 'diary_app/register.html', {'form': form})


@login_required
def diary_list(request):
    """日記一覧（作成日の降順、全文検索対応）"""
    diaries = Diary.objects.filter(author=request.user)
    
    # 検索機能
    search_query = request.GET.get('q', '')
    if search_query:
        diaries = diaries.filter(
            Q(title__icontains=search_query) | Q(content__icontains=search_query)
        )
    
    # タグ検索
    tag_query = request.GET.get('tag', '')
    if tag_query:
        diaries = diaries.filter(tags__icontains=tag_query)
    
    # カテゴリ検索
    category_query = request.GET.get('category', '')
    if category_query:
        diaries = diaries.filter(category=category_query)

    # 日付範囲フィルタ（画面表示用。印刷はブラウザの印刷機能を使用）
    start_str = request.GET.get('start', '')
    end_str = request.GET.get('end', '')
    start_date = end_date = None
    if start_str and end_str:
        try:
            start_date = datetime.strptime(start_str, '%Y-%m-%d').date()
            end_date = datetime.strptime(end_str, '%Y-%m-%d').date()
            if start_date <= end_date:
                diaries = diaries.filter(entry_date__range=(start_date, end_date))
        except ValueError:
            # 不正な日付は無視（画面表示のみのため）
            start_date = end_date = None
    
    return render(request, 'diary_app/diary_list.html', {
        'diaries': diaries,
        'search_query': search_query,
        'tag_query': tag_query,
        'category_query': category_query,
        'start_date': start_str,
        'end_date': end_str,
    })


def _render_to_pdf(template_name: str, context: dict) -> bytes | None:
    """
    HTMLテンプレートからPDFバイト列を生成するヘルパー。
    xhtml2pdf がインストールされていない場合は None を返す。
    """
    if not HAS_PDF:
        return None

    from django.template.loader import get_template
    from io import BytesIO
    from reportlab.pdfbase import pdfmetrics
    from reportlab.pdfbase.ttfonts import TTFont

    # 日本語フォントを ReportLab に登録
    font_path = os.path.join(settings.BASE_DIR, 'diary_app', 'fonts', 'NotoSansJP-Regular.ttf')
    if os.path.exists(font_path):
        try:
            pdfmetrics.registerFont(TTFont('NotoSansJP', font_path))
        except Exception:
            # 既に登録済み、またはフォント読み込みエラー時はそのまま続行
            pass

    template = get_template(template_name)
    html = template.render(context)

    result = BytesIO()
    pdf = pisa.pisaDocument(BytesIO(html.encode('utf-8')), dest=result, encoding='utf-8')
    if pdf.err:
        return None
    return result.getvalue()


@login_required
def diary_detail(request, pk):
    """日記詳細"""
    diary = get_object_or_404(Diary, pk=pk, author=request.user)
    return render(request, 'diary_app/diary_detail.html', {'diary': diary})


@login_required
def diary_print_list(request):
    """
    日記一覧をPDFとして出力（全件 / 日付範囲）
    クエリ:
      - mode=all ですべて
      - start=YYYY-MM-DD&end=YYYY-MM-DD で範囲
    """
    if not HAS_PDF:
        messages.error(request, 'PDF機能が利用できません。xhtml2pdf をインストールしてください。')
        return redirect('diary_list')

    diaries = Diary.objects.filter(author=request.user)
    mode = request.GET.get('mode', 'all')
    start_str = request.GET.get('start', '')
    end_str = request.GET.get('end', '')
    period_label = '全期間'

    if start_str and end_str:
        try:
            start_date = datetime.strptime(start_str, '%Y-%m-%d').date()
            end_date = datetime.strptime(end_str, '%Y-%m-%d').date()
        except ValueError:
            messages.error(request, '日付の形式が不正です。YYYY-MM-DD 形式で入力してください。')
            return redirect('diary_list')

        if start_date > end_date:
            messages.error(request, '開始日は終了日以前の日付を指定してください。')
            return redirect('diary_list')

        diaries = diaries.filter(entry_date__range=(start_date, end_date))
        period_label = f'{start_date:%Y年%m月%d日} 〜 {end_date:%Y年%m月%d日}'

    if not diaries.exists():
        messages.warning(request, '指定された条件に該当する日記がありません。')
        return redirect('diary_list')

    # 日本語対応フォントのパスをテンプレートに渡す（xhtml2pdf が解釈しやすい相対パス）
    font_url = "diary_app/fonts/NotoSansJP-Regular.ttf"
    pdf_bytes = _render_to_pdf('diary_app/diary_print_list.html', {
        'diaries': diaries,
        'period_label': period_label,
        'user': request.user,
        'font_path': font_url,
    })

    if pdf_bytes is None:
        messages.error(request, 'PDFの生成に失敗しました。')
        return redirect('diary_list')

    response = HttpResponse(pdf_bytes, content_type='application/pdf')
    response['Content-Disposition'] = 'inline; filename=\"diary_list.pdf\"'
    return response


@login_required
def diary_print_detail(request, pk):
    """日記1件をPDFとして出力"""
    if not HAS_PDF:
        messages.error(request, 'PDF機能が利用できません。xhtml2pdf をインストールしてください。')
        return redirect('diary_detail', pk=pk)

    diary = get_object_or_404(Diary, pk=pk, author=request.user)

    # 日本語対応フォントのパスをテンプレートに渡す（xhtml2pdf が解釈しやすい相対パス）
    font_url = "diary_app/fonts/NotoSansJP-Regular.ttf"
    pdf_bytes = _render_to_pdf('diary_app/diary_print_detail.html', {
        'diary': diary,
        'user': request.user,
        'font_path': font_url,
    })

    if pdf_bytes is None:
        messages.error(request, 'PDFの生成に失敗しました。')
        return redirect('diary_detail', pk=pk)

    filename = f'diary_{diary.entry_date:%Y%m%d}_{diary.pk}.pdf'
    response = HttpResponse(pdf_bytes, content_type='application/pdf')
    response['Content-Disposition'] = f'inline; filename=\"{filename}\"'
    return response


@login_required
def diary_create(request):
    """日記作成（カレンダーから日付を選択）"""
    # 日付が選択されているか確認
    selected_date = request.GET.get('date', '')
    
    if request.method == 'POST':
        form = DiaryForm(request.POST)
        if form.is_valid():
            diary = form.save(commit=False)
            diary.author = request.user
            diary.save()
            messages.success(request, '日記を作成しました。')
            return redirect('diary_detail', pk=diary.pk)
    else:
        # 日付が選択されている場合はフォームを表示
        if selected_date:
            form = DiaryForm(initial={'entry_date': selected_date})
            return render(request, 'diary_app/diary_form.html', {
                'form': form,
                'title': '新規作成',
            })
        # 日付が選択されていない場合はカレンダーを表示
        else:
            # 既存の日記の日付を取得（カレンダーに表示用）
            existing_dates = Diary.objects.filter(
                author=request.user
            ).values_list('entry_date', flat=True).distinct()
            return render(request, 'diary_app/diary_calendar.html', {
                'existing_dates': existing_dates,
            })


@login_required
def diary_edit(request, pk):
    """日記編集"""
    diary = get_object_or_404(Diary, pk=pk, author=request.user)
    if request.method == 'POST':
        form = DiaryForm(request.POST, instance=diary)
        if form.is_valid():
            form.save()
            messages.success(request, '日記を更新しました。')
            return redirect('diary_detail', pk=diary.pk)
    else:
        form = DiaryForm(instance=diary)
    return render(request, 'diary_app/diary_form.html', {
        'form': form,
        'diary': diary,
        'title': '編集',
    })


@login_required
def diary_delete(request, pk):
    """日記削除"""
    diary = get_object_or_404(Diary, pk=pk, author=request.user)
    if request.method == 'POST':
        diary.delete()
        messages.success(request, '日記を削除しました。')
        return redirect('diary_list')
    return render(request, 'diary_app/diary_confirm_delete.html', {'diary': diary})


def user_list(request):
    """登録者一覧"""
    users = User.objects.annotate(
        diary_count=Count('diary')
    ).order_by('-date_joined')
    
    return render(request, 'diary_app/user_list.html', {
        'users': users,
    })
