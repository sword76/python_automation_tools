from rich.console import Console
from rich.table import Table
console = Console()
table = Table(title="Отчет по автоматизации")
table.add_column("Задача", style="cyan", no_wrap=True)
table.add_column("Статус", style="magenta")
table.add_column("Время", justify="right", style="green")
table.add_row("Парсинг логов", "✅ Успешно", "1.2s")
table.add_row("Очистка кэша", "✅ Успешно", "0.05s")
table.add_row("Бэкап БД", "❌ Ошибка", "—")
console.print(table)