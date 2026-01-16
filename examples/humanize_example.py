import humanize
import datetime
print(humanize.naturalsize(1024 * 1024 * 50))
delta = datetime.timedelta(seconds=3665)
print(humanize.naturaldelta(delta))
print(humanize.apnumber(1))