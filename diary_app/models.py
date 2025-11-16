from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone
from datetime import datetime, timedelta


class Diary(models.Model):
    """日記モデル"""
    
    CATEGORY_CHOICES = [
        ('', '選択してください'),
        ('daily', '日常'),
        ('work', '仕事'),
        ('school', '学校'),
        ('health', '健康'),
        ('food', '食事'),
        ('shopping', '買い物'),
        ('emotion', '感情'),
        ('worry', '悩み'),
        ('gratitude', '感謝'),
        ('goal', '目標'),
        ('hobby', '趣味'),
        ('reading', '読書'),
        ('movie', '映画'),
        ('music', '音楽'),
        ('travel', '旅行'),
        ('sports', 'スポーツ'),
        ('family', '家族'),
        ('friend', '友人'),
        ('love', '恋愛'),
        ('idea', 'アイデア'),
        ('learning', '学習'),
        ('reflection', '振り返り'),
        ('dream', '夢'),
        ('weather', '天気'),
        ('other', 'その他'),
    ]
    
    title = models.CharField(max_length=200, verbose_name="タイトル")
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES, blank=True, verbose_name="カテゴリ")
    content = models.TextField(verbose_name="本文")
    tags = models.CharField(max_length=200, blank=True, verbose_name="タグ（カンマ区切り）")
    entry_date = models.DateField(default=timezone.now, verbose_name="日付")
    wake_up_time = models.TimeField(blank=True, null=True, verbose_name="起床時刻")
    bed_time = models.TimeField(blank=True, null=True, verbose_name="就寝時刻")
    created_at = models.DateTimeField(default=timezone.now, verbose_name="作成日時")
    updated_at = models.DateTimeField(auto_now=True, verbose_name="更新日時")
    author = models.ForeignKey(User, on_delete=models.CASCADE, verbose_name="作成者")

    class Meta:
        ordering = ['-entry_date', '-created_at']
        verbose_name = "日記"
        verbose_name_plural = "日記"

    def __str__(self):
        return self.title

    def get_tags_list(self):
        """タグをリストとして取得"""
        if self.tags:
            return [tag.strip() for tag in self.tags.split(',') if tag.strip()]
        return []
    
    def get_sleep_duration(self):
        """睡眠時間を計算して返す（時間と分のタプル）
        今朝の起床時刻 - 昨日の就寝時刻で計算
        """
        # 今日の起床時刻が必要
        if not self.wake_up_time:
            return None
        
        # 前日の日記を取得
        previous_date = self.entry_date - timedelta(days=1)
        try:
            previous_diary = Diary.objects.get(
                author=self.author,
                entry_date=previous_date
            )
        except Diary.DoesNotExist:
            # 前日の日記がない場合は不明
            return None
        
        # 前日の就寝時刻が必要
        if not previous_diary.bed_time:
            return None
        
        # 前日の就寝時刻と今日の起床時刻から計算
        bed_datetime = datetime.combine(previous_date, previous_diary.bed_time)
        wake_datetime = datetime.combine(self.entry_date, self.wake_up_time)
        
        # 時間差を計算
        duration = wake_datetime - bed_datetime
        
        # 時間と分に変換
        total_seconds = int(duration.total_seconds())
        hours = total_seconds // 3600
        minutes = (total_seconds % 3600) // 60
        
        return hours, minutes
    
    def get_sleep_duration_display(self):
        """睡眠時間を文字列として返す"""
        duration = self.get_sleep_duration()
        if duration is None:
            return "不明"
        hours, minutes = duration
        if minutes == 0:
            return f"{hours}時間"
        return f"{hours}時間{minutes}分"
