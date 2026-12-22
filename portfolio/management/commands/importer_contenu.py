import sys
from collections import Counter

from django.apps import apps
from django.core import serializers
from django.core.management.base import BaseCommand, CommandError
from django.core.management.color import no_style
from django.core.serializers.base import DeserializationError
from django.db import IntegrityError, connection, transaction


class Command(BaseCommand):
    help = ("Remplace TOUT le contenu du site par un export de « dumpdata portfolio ». "
            "Tout passe, ou rien ne change.")

    def add_arguments(self, parser):
        parser.add_argument('fichier', help="export JSON, ou - pour l'entrée standard")

    def handle(self, *args, **options):
        items = self.read(options['fichier'])
        models = list(apps.get_app_config('portfolio').get_models())
        try:
            with transaction.atomic():
                for model in models:
                    model.objects.all().delete()
                for item in items:
                    item.save()
                # Postgres ne vérifie les liens entre objets qu'à la fin : ici, avant de valider
                connection.check_constraints()
                # Les identifiants viennent de l'export : les compteurs repartent après le plus grand
                with connection.cursor() as cursor:
                    for statement in connection.ops.sequence_reset_sql(no_style(), models):
                        cursor.execute(statement)
        except IntegrityError as error:
            raise CommandError(f"Export incohérent, rien n'a changé : {error}") from error

        counts = Counter(item.object._meta.object_name for item in items)
        self.stdout.write("Contenu remplacé : " + ', '.join(f'{name} {count}' for name, count in counts.items()))

    def read(self, path):
        try:
            with (sys.stdin.buffer if path == '-' else open(path, 'rb')) as source:
                items = list(serializers.deserialize('json', source))
        except (OSError, DeserializationError) as error:
            raise CommandError(f"Export illisible, rien n'a changé : {error.__cause__ or error}") from error

        # Un export complet de la base contiendrait aussi les comptes : ils n'ont rien à faire ici
        others = {item.object._meta.label for item in items if item.object._meta.app_label != 'portfolio'}
        if others:
            raise CommandError(f"Export refusé, il contient autre chose que le portfolio : {', '.join(sorted(others))}")
        # Vide ou partiel, il effacerait le reste du site
        if not any(item.object._meta.object_name == 'Profile' for item in items):
            raise CommandError("Export refusé, il est incomplet : aucun profil dedans")
        return items
