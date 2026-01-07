from datetime import datetime
import csv
import sys

class Work:
    months_names = {
        '01': 'leden',
        '02': 'unor',
        '03': 'brezen',
        '04': 'duben',
        '05': 'kveten',
        '06': 'cerven',
        '07': 'cervenec',
        '08': 'srpen',
        '09': 'zari',
        '10': 'rijen',
        '11': 'listopad',
        '12': 'prosinec',
    }

    def __init__(self, company):
        self.company = company
        self.begin_time = datetime.today()
        self.file_name = self.compose_file_name()

    def set_finnish_time(self):
        self.end_time = datetime.today()

    def get_duration(self):
        return self.end_time - self.begin_time
    
    def compose_file_name(self):
        year = self.begin_time.year
        month_num = self.begin_time.strftime('%m')
        month_txt = self.months_names[month_num]
        file_name = f'{year}_{month_num}_{month_txt}.csv'
        
        return file_name

    def write_csv_file(self):
        # TODO: better check the first line of file
        try:
            with open(self.file_name, mode='x') as csv_file:
                csv_writer = csv.writer(csv_file, delimiter=',')
                csv_writer.writerow(['date', 'begin_time', 'end_time', 'duratin', 'company'])

        except FileExistsError:
            pass

        finally:
            with open(self.file_name, mode='a') as csv_file:
                csv_writer = csv.writer(csv_file, delimiter=',')
                csv_writer.writerow([self.begin_time.strftime('%d.%m.%Y'),
                                    self.begin_time.strftime('%H.%M'), 
                                    self.end_time.strftime('%H.%M'), 
                                    self.get_duration(), 
                                    self.company])


def get_first_argument():
    try:
        return sys.argv[1]
    except IndexError:
        print('Je potřeba zadat právě jeden argument - název společnosti/činnosti.')
        sys.exit()

def start():
    print()
    work = Work(get_first_argument())
    print(f'Zahájil si práci "{work.company}" v {work.begin_time.strftime("%H:%M")}.')
    input('Až skončíš stiskni Enter.')

    work.set_finnish_time()
    print(f'Pracoval si {work.get_duration().seconds // 3600} hodin a {work.get_duration().seconds // 60} minut.')
    print(f'Zapisuji do souboru: {work.file_name}')
    work.write_csv_file()

if __name__ == '__main__':
    start()