from supabase import create_client, Client

# 1. Credenciales de conexion
URL = "https://mwduceubfkvqdjbkddur.supabase.co"
KEY = "sb_publishable__rsQT9bUsEhUnZf6Lkj_KA_hpgf0E0n"

supabase: Client = create_client(URL, KEY)

print("=== SISTEMA DE REGISTRO DE USUARIOS ===")
correo = input("Ingresa tu correo electronico: ")
contrasena = input("Crea una contraseña (minimo 6 caracteres): ")
try: 
    respuesta=supabase.auth.sign_up({
# 2. Re"email": correo,
"password": contrasena
})
print("\n¡Registro exitoso!")
print("Se ha enviado un correo de verificacion a:", correo)
print("Revisa tu bandeja de entrada o carpeta de spam.")
except Exception as error:
print("\nOcurrio un error al registrar:", error)