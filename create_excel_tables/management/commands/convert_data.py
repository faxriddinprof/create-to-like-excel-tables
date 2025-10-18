from django.core.management.base import BaseCommand

from create_excel_tables.models import Spreadsheet


class Command(BaseCommand):
    help = (
        "Convert spreadsheet.data from list of dicts to list of lists and set columns"
    )

    def handle(self, *args, **options):
        qs = Spreadsheet.objects.all()
        for s in qs:
            d = s.data
            if isinstance(d, list) and d and isinstance(d[0], dict):
                keys = list(d[0].keys())
                rows = [[row.get(k, "") for k in keys] for row in d]
                s.data = rows
                s.columns = [
                    {"id": f"C{i+1}", "title": k, "formula": None}
                    for i, k in enumerate(keys)
                ]
                s.save()
                self.stdout.write(
                    self.style.SUCCESS(f"Converted spreadsheet id={s.id} name={s.name}")
                )
            else:
                self.stdout.write(f"No change for id={s.id}")
