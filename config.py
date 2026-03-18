class Config:
    SECRET_KEY = 'secret123'
    SQLALCHEMY_DATABASE_URI = 'sqlite:///expenses.db'
    SQLALCHEMY_TRACK_MODIFICATIONS = False

    # Mail config
    MAIL_SERVER = 'smtp.gmail.com'
    MAIL_PORT = 587
    MAIL_USE_TLS = True
    MAIL_USERNAME = 'piyushrajora264@gmail.com'
    MAIL_PASSWORD = 'nxkhqfaiztrcuyyp'