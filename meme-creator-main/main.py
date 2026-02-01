# Импорт
from flask import Flask, render_template, request, send_from_directory

app = Flask(__name__)

# Результаты формы
@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        # Получаем выбранное изображение
        selected_image = request.form.get('image-selector')

        # Задание №2. Получаем текст
        text_top = request.form.get('text_top', '')
        text_bottom = request.form.get('text_bottom', '')

        # Задание №3. Получаем расположение текста и цвет
        text_top_y = request.form.get('text_top_y', '0')  
        text_bottom_y = request.form.get('text_bottom_y', '0')  
        selected_color = request.form.get('color_selector', '#000000')  

        return render_template('index.html', 
                               selected_image=selected_image, 
                               text_top=text_top,
                               text_bottom=text_bottom,
                               text_top_y=text_top_y,
                               text_bottom_y=text_bottom_y,
                               selected_color=selected_color
                               )
    else:
        # отображаем первое изображение по умолчанию
        return render_template('index.html', selected_image='logo.svg', text_top='', text_bottom='',
                               text_top_y='0', text_bottom_y='0', selected_color='#000000')

@app.route('/static/img/<path:path>')
def serve_images(path):
    return send_from_directory('static/img', path)

app.run(debug=True)
