from flask import Flask

app = Flask(__name__)

@app.route('/')
def index():
    """Главная страница"""
    with open('index.html', 'r', encoding='utf-8') as file:
        html_content = file.read()
    return html_content

@app.route('/catalog')
def catalog():
    """Страница каталога"""
    with open('catalog.html', 'r', encoding='utf-8') as file:
        html_content = file.read()
    return html_content

@app.route('/category')
def category():
    """Страница заказов (как у вас в навигации)"""
    with open('category.html', 'r', encoding='utf-8') as file:
        html_content = file.read()
    return html_content

@app.route('/contacts')
def contacts():
    """Страница контактов"""
    with open('contacts.html', 'r', encoding='utf-8') as file:
        html_content = file.read()
    return html_content

if __name__ == '__main__':
    app.run(debug=True, port=5000)