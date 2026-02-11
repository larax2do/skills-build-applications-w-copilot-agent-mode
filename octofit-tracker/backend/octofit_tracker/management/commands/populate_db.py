from django.core.management.base import BaseCommand
from octofit_tracker.models import User, Team, Activity, Workout, Leaderboard
from datetime import date

class Command(BaseCommand):
    help = 'Populate the octofit_db database with test data'

    def handle(self, *args, **options):
        # Limpa dados existentes
        Leaderboard.objects.all().delete()
        Activity.objects.all().delete()
        Workout.objects.all().delete()
        User.objects.all().delete()
        Team.objects.all().delete()

        # Cria times
        marvel = Team.objects.create(name='marvel', description='Time Marvel')
        dc = Team.objects.create(name='dc', description='Time DC')

        # Cria usuários
        tony = User.objects.create(email='tony@stark.com', name='Tony Stark', team=marvel.name)
        steve = User.objects.create(email='steve@rogers.com', name='Steve Rogers', team=marvel.name)
        bruce = User.objects.create(email='bruce@wayne.com', name='Bruce Wayne', team=dc.name)
        diana = User.objects.create(email='diana@themyscira.com', name='Diana Prince', team=dc.name)

        # Cria atividades
        Activity.objects.create(user=tony, type='corrida', duration=30, date=date(2024,1,1))
        Activity.objects.create(user=steve, type='bicicleta', duration=45, date=date(2024,1,2))
        Activity.objects.create(user=bruce, type='natação', duration=60, date=date(2024,1,3))
        Activity.objects.create(user=diana, type='corrida', duration=50, date=date(2024,1,4))

        # Cria treinos
        Workout.objects.create(name='Treino Marvel', description='Treino dos heróis Marvel', difficulty='médio')
        Workout.objects.create(name='Treino DC', description='Treino dos heróis DC', difficulty='difícil')

        # Cria leaderboard
        Leaderboard.objects.create(user=tony, points=100)
        Leaderboard.objects.create(user=steve, points=80)
        Leaderboard.objects.create(user=bruce, points=120)
        Leaderboard.objects.create(user=diana, points=110)

        self.stdout.write(self.style.SUCCESS('Banco octofit_db populado com dados de teste!'))
