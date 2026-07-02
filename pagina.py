import customtkinter as ctk

ctk.set_appearance_mode('dark')

def validar_login():
    usuario = entry_usuario.get()
    senha = entry_senha.get()

    if usuario == 'admin' and senha == '1234':
        print('Login bem-sucedido!')
        resultado_login.configure(text='Login bem-sucedido!', text_color='green')
    else:
        resultado_login.configure(text='Usuário ou senha incorretos.', text_color='red')

app = ctk.CTk()
app.title('Sistema de Login')
app.geometry('300x300')

Labelusuario = ctk.CTkLabel(app, text='Usuário:')
Labelusuario.pack(pady=10)

entry_usuario = ctk.CTkEntry(app, placeholder_text='Digite seu usuário')
entry_usuario.pack(pady=10)

Labelsenha = ctk.CTkLabel(app, text='Senha:')
Labelsenha.pack(pady=10)

entry_senha = ctk.CTkEntry(app, placeholder_text='Digite sua senha')
entry_senha.pack(pady=10)

button_login = ctk.CTkButton(app, text='Login',command=validar_login)
button_login.pack(pady=10)

resultado_login = ctk.CTkLabel(app, text='')
resultado_login.pack(pady=10)

app.mainloop()