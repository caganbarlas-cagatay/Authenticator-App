from urllib import response

import pytest
import sqlite3
import os
from registration.registration import create_db, add_user, authenticate_user, display_users

@pytest.fixture(scope="module")
def setup_database():
    """Testlerden önce veri tabanını oluşturmak ve testlerden sonra temizlemek için kullanılan test düzeneği."""
    create_db()
    yield
    try:
        os.remove('users.db')
    except PermissionError:
        pass

@pytest.fixture
def connection():
    """Test sırasında veri tabanı bağlantısı oluşturur ve testten sonra bağlantıyı kapatır."""
    conn = sqlite3.connect('users.db')
    yield conn
    conn.close()


def test_create_db(setup_database, connection):
    """Veri tabanı ve 'users' tablosunun oluşturulmasını test eder."""
    cursor = connection.cursor()
    cursor.execute("SELECT name FROM sqlite_master WHERE type='table' AND name='users';")
    table_exists = cursor.fetchone()
    assert table_exists, "'users' tablosu veri tabanında bulunmalıdır."

def test_add_new_user(setup_database, connection):
    """Yeni bir kullanıcının eklenmesini test eder."""
    add_user('testuser', 'testuser@example.com', 'password123')
    cursor = connection.cursor()
    cursor.execute("SELECT * FROM users WHERE username='testuser';")
    user = cursor.fetchone()
    assert user, "Kullanıcı veri tabanına eklenmiş olmalıdır."

# İşte yazabileceğiniz bazı testler:
"""
Var olan bir kullanıcı adıyla kullanıcı eklemeye çalışmayı test etme.
Başarılı kullanıcı doğrulamasını test etme.
Var olmayan bir kullanıcıyla doğrulama yapmayı test etme.
Yanlış şifreyle doğrulama yapmayı test etme.
Kullanıcı listesinin doğru şekilde görüntülenmesini test etme.
"""
#-----Var olan bir kullanıcı adıyla kullanıcı eklemeye çalışmayı test etme.
def test_add_existing_user(setup_database):
    add_user('existing_username', 'existing@gmail.com', 'name123')
    response = add_user('existing_username', 'existing1453@gmail.com', 'name124')
    assert response == False, "Var olan bir kullanıcı adıyla kullanıcı eklenmemelidir."

#-------Var olmayan bir kullanıcıyla doğrulama yapmayı test etme.
def test_authenticate_noneexistent_user(setup_database):
    assert authenticate_user("noneexistent_user", "noneexistent_password") == False

#---------Başarılı kullanıcı doğrulamasını test etme
def test_authenticate_user_success(setup_database):
    add_user("userman", "usermanseverkisi@gmail.com","userman1453fatihmehmet")
    assert authenticate_user("userman","userman1453fatihmehmet") == True