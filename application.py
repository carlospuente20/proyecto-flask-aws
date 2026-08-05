from flask import Flask

application = Flask(__name__)

@application.route('/')
def hello_world():
    return '¡Hola desde AWS Elastic Beanstalk con Flask!'

if __name__ == '__main__':
    application.run(debug=True)