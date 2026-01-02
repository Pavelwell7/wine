import datetime
import pandas
from http.server import HTTPServer, SimpleHTTPRequestHandler
from jinja2 import Environment, FileSystemLoader, select_autoescape
from scripts import calculate_years
from collections import defaultdict
from environs import Env


def main():

    env = Env()
    env.read_env()
    file_xlsx = env('FILE_XLSX')
    sheet_xlsx = env('SHEET_XLSX')
    envir = Environment(
        loader=FileSystemLoader('.'),
        autoescape=select_autoescape(['html', 'xml'])
    )

    template = envir.get_template('template.html')
    now = datetime.datetime.now()
    years_together = now.year - 1920
    year_together_forever = calculate_years(years_together)
    excel_data_df = pandas.read_excel(file_xlsx, sheet_name=sheet_xlsx,
                                      usecols=[
                                          'Категория', 'Название', 'Сорт',
                                          'Цена', 'Картинка', 'Акция',
                                      ]
                                      )
    excel_data_df['Сорт'] = excel_data_df['Сорт'].fillna('')
    excel_data_df['Акция'] = excel_data_df['Акция'].fillna('')
    excel_data_df['is_true'] = excel_data_df['Акция'] == 'Выгодное предложение'
    wines = excel_data_df.to_dict('records')
    grouped_wines = defaultdict(list)
    for wine in wines:
        category = wine['Категория']
        grouped_wines[category].append(wine)
    rendered_page = template.render(
        years_text=year_together_forever,
        wines=grouped_wines
    )

    with open('index.html', 'w', encoding="utf8") as file:
        file.write(rendered_page)

    server = HTTPServer(('0.0.0.0', 8000), SimpleHTTPRequestHandler)
    server.serve_forever()


if __name__ == '__main__':
    main()

