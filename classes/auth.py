import hashlib

import requests


def get_encrypted_password(d):
    token = d['challenge']
    login = d['login']
    realm = d['realm']
    password = d['password']

    # Аналог LI.V.hashStr, предположим, что это SHA-256 от строки
    p = hashlib.md5(f"{login}:{realm}:{password}".encode()).hexdigest()
    # print(p)
    # Создаем SHA-256 объект
    d = hashlib.sha256()

    # Обновляем хеш строкой token + p
    d.update((token + p).encode())

    # Возвращаем хеш в HEX
    return d.hexdigest()


def get_headers(cookie=None):
    return {
            'Content-Type': 'application/json',
            'Cookie': cookie,
            'Accept': 'application/json, text/plain, */*'
        }




def get_challenge(url_auth: str, _cookie):
    _headers = get_headers(_cookie)
    _r = requests.get(url_auth, headers=_headers)
    # print(_r.status_code)
    _challenge = _r.headers.get('X-NDM-Challenge')
    _realm = _r.headers.get('X-NDM-Realm')
    _set_cookie = _r.headers.get('Set-Cookie').split(';')[0]
    if _cookie is None:
        return get_challenge(url_auth, _set_cookie)
    else:
        return {'cookie': _set_cookie, 'challenge': _challenge, 'realm': _realm}

def auth(url_auth: str, login=None, password=None):
    _auth_challenge = get_challenge(url_auth,None)
    _challenge = _auth_challenge.get('challenge')
    _realm = _auth_challenge.get('realm')
    _cookie = _auth_challenge.get('cookie')
    _headers = get_headers(_cookie)
    _data = {'challenge': _challenge,
            'realm': _realm,
            'login': login,
            'password': password
            }
    _password = get_encrypted_password(_data)
    _auth_payload = f'{{"login": "{login}", "password": "{_password}"}}'
    _r = requests.post(url_auth, data=_auth_payload, headers=_headers)
    if _r.status_code == 200:
        return _headers
    if _r.status_code == 400:
        raise Exception('Bad request! Please check your login and password.')
    if _r.status_code == 403:
        raise Exception('Not authorized!')
    if _r.status_code == 401:
        raise Exception('Login or password is incorrect!')
