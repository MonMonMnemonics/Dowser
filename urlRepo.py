#------------- OBSFUCATION AGAINST CRAWLER -------------
import base64, jwt
jwt_key = 'AdAstraPerAspera'
encoded_jwt = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJ1cmwiOiJhSFIwY0hNNkx5OTNkM2N1YVdSNExtTnZMbWxrTDNCeWFXMWhjbmt2VkhKaFpHbHVaMU4xYlcxaGNua3ZSMlYwVTNSdlkydFRkVzF0WVhKNSJ9.1nji16qhMp9mpH8ff0oNV31gtH-urBYM3OlpWZ9D2MU"

def getStockUrl():
    decoded_url = base64.b64decode(jwt.decode(encoded_jwt, jwt_key, algorithms=["HS256"])['url']).decode('utf-8')
    return(decoded_url)