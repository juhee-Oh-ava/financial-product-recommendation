from django.core.management.base import BaseCommand
from recommands.services.deposit_service import fetch_and_save_deposits

class Command(BaseCommand):
    help = "공공데이터 예적금 API를 호출하여 DB에 저장합니다."

    def handle(self, *args, **options):
        self.stdout.write("예적금 데이터 수집 시작")
        fetch_and_save_deposits()
        self.stdout.write(self.style.SUCCESS("예적금 데이터 수집 완료"))
