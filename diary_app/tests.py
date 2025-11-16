from django.test import TestCase, Client
from django.contrib.auth.models import User
from django.urls import reverse
from django.utils import timezone
import datetime
from .models import Diary
from . import views as diary_views


class DiaryTestCase(TestCase):
    """日記アプリの簡易テスト"""
    
    def setUp(self):
        """テストデータの準備"""
        self.client = Client()
        # テストユーザーを作成
        self.user = User.objects.create_user(
            username='testuser',
            password='testpass123'
        )
        # ログイン
        self.client.login(username='testuser', password='testpass123')
        
        # テスト用日記を作成
        self.diary = Diary.objects.create(
            title='テスト日記',
            content='これはテスト用の日記です。',
            tags='テスト, 開発',
            entry_date=timezone.now().date(),
            wake_up_time=datetime.time(hour=7, minute=30),
            bed_time=datetime.time(hour=23, minute=0),
            author=self.user
        )
    
    def test_diary_creation(self):
        """日記作成のテスト"""
        response = self.client.get(reverse('diary_create'))
        self.assertEqual(response.status_code, 200)
        
        # 日記を作成
        response = self.client.post(reverse('diary_create'), {
            'title': '新しい日記',
            'category': 'daily',
            'content': '新しい日記の内容です。',
            'entry_date': timezone.now().date().isoformat(),
            'wake_up_time': '06:45',
            'bed_time': '22:30',
            'tags': '日記, テスト',
        })
        # リダイレクトを確認
        self.assertEqual(response.status_code, 302)
        # 日記が作成されたか確認
        self.assertTrue(Diary.objects.filter(title='新しい日記').exists())
    
    def test_diary_list(self):
        """日記一覧のテスト"""
        response = self.client.get(reverse('diary_list'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, self.diary.title)
    
    def test_diary_detail(self):
        """日記詳細のテスト"""
        response = self.client.get(reverse('diary_detail', args=[self.diary.pk]))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, self.diary.title)
        self.assertContains(response, self.diary.content)
    
    def test_diary_edit(self):
        """日記編集のテスト"""
        response = self.client.get(reverse('diary_edit', args=[self.diary.pk]))
        self.assertEqual(response.status_code, 200)
        
        # 日記を更新
        response = self.client.post(reverse('diary_edit', args=[self.diary.pk]), {
            'title': '更新された日記',
            'category': 'work',
            'content': '更新された内容です。',
            'entry_date': timezone.now().date().isoformat(),
            'wake_up_time': '07:15',
            'bed_time': '22:45',
            'tags': '更新, テスト',
        })
        self.assertEqual(response.status_code, 302)
        
        # 更新を確認
        self.diary.refresh_from_db()
        self.assertEqual(self.diary.title, '更新された日記')
    
    def test_diary_delete(self):
        """日記削除のテスト"""
        diary_pk = self.diary.pk
        response = self.client.post(reverse('diary_delete', args=[diary_pk]))
        self.assertEqual(response.status_code, 302)
        # 削除を確認
        self.assertFalse(Diary.objects.filter(pk=diary_pk).exists())
    
    def test_search_functionality(self):
        """全文検索機能のテスト"""
        # タイトルで検索
        response = self.client.get(reverse('diary_list'), {'q': 'テスト'})
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, self.diary.title)
        
        # 本文で検索
        response = self.client.get(reverse('diary_list'), {'q': 'テスト用'})
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, self.diary.content[:50])
    
    def test_tags_functionality(self):
        """タグ機能のテスト"""
        # get_tags_listメソッドのテスト
        tags_list = self.diary.get_tags_list()
        self.assertEqual(len(tags_list), 2)
        self.assertIn('テスト', tags_list)
        self.assertIn('開発', tags_list)
    
    def test_ordering(self):
        """作成日の降順表示のテスト"""
        # 新しい日記を作成
        new_diary = Diary.objects.create(
            title='新しい日記',
            content='新しい内容',
            author=self.user
        )
        
        diaries = Diary.objects.filter(author=self.user)
        # 最初の要素が最新であることを確認
        self.assertEqual(diaries[0], new_diary)
    
    def test_user_authentication(self):
        """ユーザー認証のテスト"""
        # ログアウト
        self.client.logout()
        
        # ログインしていない状態で日記一覧にアクセス
        response = self.client.get(reverse('diary_list'))
        # ログインページにリダイレクトされる
        self.assertEqual(response.status_code, 302)
        self.assertIn('/login', response.url)

    def test_print_list_view(self):
        """一覧PDF出力ビューのテスト（PDFライブラリ有無に依存しない）"""
        # 全期間印刷
        response = self.client.get(reverse('diary_print_list'), {'mode': 'all'})
        if diary_views.HAS_PDF:
            self.assertEqual(response.status_code, 200)
            self.assertEqual(response['Content-Type'], 'application/pdf')
        else:
            # ライブラリが無い場合はリダイレクト
            self.assertEqual(response.status_code, 302)
            self.assertEqual(response.url, reverse('diary_list'))

    def test_print_detail_view(self):
        """明細PDF出力ビューのテスト（PDFライブラリ有無に依存しない）"""
        response = self.client.get(reverse('diary_print_detail', args=[self.diary.pk]))
        if diary_views.HAS_PDF:
            self.assertEqual(response.status_code, 200)
            self.assertEqual(response['Content-Type'], 'application/pdf')
        else:
            self.assertEqual(response.status_code, 302)
            self.assertEqual(response.url, reverse('diary_detail', args=[self.diary.pk]))
