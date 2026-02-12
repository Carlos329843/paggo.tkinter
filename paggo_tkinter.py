import tkinter as tk
from tkinter import ttk, messagebox
import re

class Usuario:
    def __init__(self, email, senha, nome=None, telefone=None):
        self.email = email
        self.senha = senha
        self.nome = nome
        self.telefone = telefone
        self.logado = False
    
    def fazer_login(self, email, senha):
        if email.lower().strip() == self.email.lower() and senha == self.senha:
            self.logado = True
            return True
        return False
    
    def fazer_logout(self):
        self.logado = False
    
    def __str__(self):
        return f"Usuário: {self.nome if self.nome else 'Anônimo'} ({self.email})"

class SistemaPaggo:
    def __init__(self):
        self.usuarios = []
        self.usuario_atual = None
    
    def validar_email(self, email):
        if not email or '@' not in email or '.' not in email:
            return False
        
        padrao_email = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
        return re.match(padrao_email, email) is not None
    
    def validar_senha(self, senha):
        if len(senha) < 8:
            return False, "A senha deve ter pelo menos 8 caracteres"
        
        caracteres_especiais = set('@!#')
        if not any(caracter in senha for caracter in caracteres_especiais):
            return False, "A senha deve conter pelo menos um destes símbolos: @, !, #"
        
        return True, "Senha válida"
    
    def cadastrar_usuario(self, email, senha, nome=None, telefone=None):
        if not email or not email.strip():
            return False, "Email é obrigatório"
        
        email = email.strip().lower()
        
        if not self.validar_email(email):
            return False, "Formato de email inválido. Exemplo: usuario@exemplo.com"
        
        senha_valida, mensagem_senha = self.validar_senha(senha)
        if not senha_valida:
            return False, mensagem_senha
        
        for usuario in self.usuarios:
            if usuario.email.lower() == email:
                return False, "Email já cadastrado."
        
        novo_cliente = Usuario(email, senha, nome, telefone)
        self.usuarios.append(novo_cliente)
        return True, "Cadastro realizado com sucesso!"
    
    def fazer_login(self, email, senha):
        if not email or not senha:
            return False, "Email e senha são obrigatórios"
        
        email = email.strip().lower()
        
        for usuario in self.usuarios:
            if usuario.fazer_login(email, senha):
                self.usuario_atual = usuario
                return True, f"Bem-vindo, {usuario.nome if usuario.nome else 'Cliente'}!"
        
        return False, "Email ou senha incorretos."

class PaggoApp:
    def __init__(self, root):
        self.root = root
        self.sistema = SistemaPaggo()
        self.setup_ui()
    
    def setup_ui(self):
        self.root.title("PAGGO - Sistema de Pagamentos")
        self.root.geometry("500x700")
        self.root.configure(bg='white')
        self.root.resizable(False, False)
        
        self.show_main()
    
    def clear_frame(self):
        for widget in self.root.winfo_children():
            widget.destroy()
    
    def show_main(self):
        self.clear_frame()
        
        # Frame principal
        main_frame = tk.Frame(self.root, bg='white')
        main_frame.pack(fill='both', expand=True, padx=40, pady=40)
        
        # Logo
        title_label = tk.Label(main_frame, text="PAGGO", 
                              font=('Arial', 32, 'bold'),
                              bg='white', fg='#0066cc')
        title_label.pack(pady=(20, 5))
        
        subtitle_label = tk.Label(main_frame, text="Sistema de Pagamentos Inteligente",
                                 font=('Arial', 11),
                                 bg='white', fg='#666666')
        subtitle_label.pack(pady=(0, 40))
        
        # Botões
        # Criar Conta (Azul)
        criar_btn = tk.Button(main_frame, text="📝 Criar Conta",
                             command=self.show_cadastro,
                             bg='#0066cc', fg='white',
                             font=('Arial', 12, 'bold'),
                             width=25, height=2,
                             relief='flat', cursor='hand2')
        criar_btn.pack(pady=10)
        criar_btn.bind('<Enter>', lambda e: criar_btn.config(bg='#0052a3'))
        criar_btn.bind('<Leave>', lambda e: criar_btn.config(bg='#0066cc'))
        
        # Fazer Login (Branco com borda)
        login_btn = tk.Button(main_frame, text="🔐 Fazer Login",
                             command=self.show_login,
                             bg='white', fg='#0066cc',
                             font=('Arial', 12),
                             width=25, height=2,
                             relief='solid', borderwidth=1,
                             cursor='hand2')
        login_btn.pack(pady=10)
        login_btn.bind('<Enter>', lambda e: login_btn.config(bg='#f0f7ff'))
        login_btn.bind('<Leave>', lambda e: login_btn.config(bg='white'))
        
        # Status
        self.status_label = tk.Label(main_frame, 
                                    text="Status: Não logado",
                                    font=('Arial', 10),
                                    bg='white', fg='#666666')
        self.status_label.pack(pady=40)
        
        self.update_status()
    
    def update_status(self):
        if self.sistema.usuario_atual:
            usuario = self.sistema.usuario_atual
            nome = usuario.nome if usuario.nome else usuario.email.split('@')[0]
            self.status_label.config(text=f"Status: Logado como {nome}")
        else:
            self.status_label.config(text="Status: Não logado")
    
    def toggle_senha_visibilidade(self, entry, button):
        if entry.cget('show') == '*':
            entry.config(show='')
            button.config(text='🙈')
        else:
            entry.config(show='*')
            button.config(text='👁️')
    
    def show_cadastro(self):
        self.clear_frame()
        
        # Frame principal
        main_frame = tk.Frame(self.root, bg='white')
        main_frame.pack(fill='both', expand=True, padx=40, pady=30)
        
        # Título
        title_label = tk.Label(main_frame, text="Criar Conta",
                              font=('Arial', 24, 'bold'),
                              bg='white', fg='#0066cc')
        title_label.pack(pady=(10, 5))
        
        subtitle_label = tk.Label(main_frame, text="Preencha seus dados para começar",
                                 font=('Arial', 10),
                                 bg='white', fg='#666666')
        subtitle_label.pack(pady=(0, 30))
        
        # Formulário
        form_frame = tk.Frame(main_frame, bg='white')
        form_frame.pack(fill='x')
        
        # Nome completo
        nome_label = tk.Label(form_frame, text="Nome completo",
                             font=('Arial', 10, 'bold'),
                             bg='white', fg='#333333', anchor='w')
        nome_label.pack(fill='x', pady=(0, 5))
        
        nome_entry = tk.Entry(form_frame, font=('Arial', 11),
                             bg='#f8f8f8', fg='#333333',
                             relief='solid', borderwidth=1,
                             highlightthickness=1, highlightcolor='#0066cc',
                             highlightbackground='#cccccc')
        nome_entry.pack(fill='x', pady=(0, 15), ipady=8)
        
        # E-mail
        email_label = tk.Label(form_frame, text="E-mail",
                              font=('Arial', 10, 'bold'),
                              bg='white', fg='#333333', anchor='w')
        email_label.pack(fill='x', pady=(0, 5))
        
        email_entry = tk.Entry(form_frame, font=('Arial', 11),
                              bg='#f8f8f8', fg='#333333',
                              relief='solid', borderwidth=1,
                              highlightthickness=1, highlightcolor='#0066cc',
                              highlightbackground='#cccccc')
        email_entry.pack(fill='x', pady=(0, 5), ipady=8)
        
        email_hint = tk.Label(form_frame, text="exemplo@email.com",
                             font=('Arial', 9),
                             bg='white', fg='#999999', anchor='w')
        email_hint.pack(fill='x', pady=(0, 15))
        
        # Telefone
        telefone_label = tk.Label(form_frame, text="Telefone",
                                 font=('Arial', 10, 'bold'),
                                 bg='white', fg='#333333', anchor='w')
        telefone_label.pack(fill='x', pady=(0, 5))
        
        telefone_frame = tk.Frame(form_frame, bg='white')
        telefone_frame.pack(fill='x', pady=(0, 15))
        
        ddd_entry = tk.Entry(telefone_frame, width=8, font=('Arial', 11),
                            bg='#f8f8f8', fg='#333333',
                            relief='solid', borderwidth=1,
                            highlightthickness=1, highlightcolor='#0066cc',
                            highlightbackground='#cccccc')
        ddd_entry.insert(0, "+55")
        ddd_entry.pack(side='left', padx=(0, 10), ipady=8)
        
        numero_entry = tk.Entry(telefone_frame, font=('Arial', 11),
                               bg='#f8f8f8', fg='#333333',
                               relief='solid', borderwidth=1,
                               highlightthickness=1, highlightcolor='#0066cc',
                               highlightbackground='#cccccc')
        numero_entry.insert(0, "DDD + número")
        numero_entry.pack(side='left', fill='x', expand=True, ipady=8)
        
        # Senha
        senha_label = tk.Label(form_frame, text="Senha",
                              font=('Arial', 10, 'bold'),
                              bg='white', fg='#333333', anchor='w')
        senha_label.pack(fill='x', pady=(0, 5))
        
        senha_frame = tk.Frame(form_frame, bg='white')
        senha_frame.pack(fill='x', pady=(0, 5))
        
        senha_entry = tk.Entry(senha_frame, font=('Arial', 11),
                              bg='#f8f8f8', fg='#333333',
                              relief='solid', borderwidth=1, show='*',
                              highlightthickness=1, highlightcolor='#0066cc',
                              highlightbackground='#cccccc')
        senha_entry.pack(side='left', fill='x', expand=True, ipady=8)
        
        senha_button = tk.Button(senha_frame, text='👁️', width=3,
                                command=lambda: self.toggle_senha_visibilidade(senha_entry, senha_button),
                                bg='white', fg='#666666',
                                relief='flat', cursor='hand2')
        senha_button.pack(side='left', padx=(5, 0), ipady=4)
        
        # Requisito de senha
        requisito_label = tk.Label(form_frame, 
                                  text="☐ Deve ter pelo menos 8 caracteres e conter @, ! ou #",
                                  font=('Arial', 9),
                                  bg='white', fg='#666666', anchor='w')
        requisito_label.pack(fill='x', pady=(0, 30))
        
        # Função de cadastro
        def cadastrar():
            nome = nome_entry.get().strip()
            email = email_entry.get().strip()
            senha = senha_entry.get()
            telefone = f"{ddd_entry.get()} {numero_entry.get()}"
            
            if not email or not senha:
                messagebox.showwarning("Campos obrigatórios", "E-mail e senha são obrigatórios!")
                return
            
            success, message = self.sistema.cadastrar_usuario(email, senha, nome, telefone)
            
            messagebox.showinfo("Cadastro", message)
            if success:
                self.sistema.fazer_login(email, senha)
                self.show_main()
        
        # BOTÃO CONTINUAR (CORRIGIDO)
        continuar_btn = tk.Button(main_frame, text="Continuar",
                                  command=cadastrar,
                                  bg='#0066cc', fg='white',
                                  font=('Arial', 12, 'bold'),
                                  width=20, height=2,
                                  relief='flat', cursor='hand2')
        continuar_btn.pack(pady=20)
        continuar_btn.bind('<Enter>', lambda e: continuar_btn.config(bg='#0052a3'))
        continuar_btn.bind('<Leave>', lambda e: continuar_btn.config(bg='#0066cc'))
        
        # Link para voltar
        voltar_label = tk.Label(main_frame, text="← Voltar",
                                font=('Arial', 10),
                                bg='white', fg='#0066cc',
                                cursor='hand2')
        voltar_label.pack(pady=10)
        voltar_label.bind('<Button-1>', lambda e: self.show_main())
        voltar_label.bind('<Enter>', lambda e: voltar_label.config(fg='#0052a3'))
        voltar_label.bind('<Leave>', lambda e: voltar_label.config(fg='#0066cc'))
    
    def show_login(self):
        self.clear_frame()
        
        # Frame principal
        main_frame = tk.Frame(self.root, bg='white')
        main_frame.pack(fill='both', expand=True, padx=40, pady=40)
        
        # Título
        title_label = tk.Label(main_frame, text="Fazer Login",
                              font=('Arial', 24, 'bold'),
                              bg='white', fg='#0066cc')
        title_label.pack(pady=(10, 5))
        
        subtitle_label = tk.Label(main_frame, text="Digite seu e-mail para iniciar sessão",
                                 font=('Arial', 10),
                                 bg='white', fg='#666666')
        subtitle_label.pack(pady=(0, 30))
        
        # Formulário
        form_frame = tk.Frame(main_frame, bg='white')
        form_frame.pack(fill='x', pady=20)
        
        # E-mail
        email_label = tk.Label(form_frame, text="E-mail",
                              font=('Arial', 10, 'bold'),
                              bg='white', fg='#333333', anchor='w')
        email_label.pack(fill='x', pady=(0, 5))
        
        email_entry = tk.Entry(form_frame, font=('Arial', 11),
                              bg='#f8f8f8', fg='#333333',
                              relief='solid', borderwidth=1,
                              highlightthickness=1, highlightcolor='#0066cc',
                              highlightbackground='#cccccc')
        email_entry.pack(fill='x', pady=(0, 15), ipady=8)
        
        # Senha
        senha_label = tk.Label(form_frame, text="Senha",
                              font=('Arial', 10, 'bold'),
                              bg='white', fg='#333333', anchor='w')
        senha_label.pack(fill='x', pady=(0, 5))
        
        senha_frame = tk.Frame(form_frame, bg='white')
        senha_frame.pack(fill='x', pady=(0, 20))
        
        senha_entry = tk.Entry(senha_frame, font=('Arial', 11),
                              bg='#f8f8f8', fg='#333333',
                              relief='solid', borderwidth=1, show='*',
                              highlightthickness=1, highlightcolor='#0066cc',
                              highlightbackground='#cccccc')
        senha_entry.pack(side='left', fill='x', expand=True, ipady=8)
        
        senha_button = tk.Button(senha_frame, text='👁️', width=3,
                                command=lambda: self.toggle_senha_visibilidade(senha_entry, senha_button),
                                bg='white', fg='#666666',
                                relief='flat', cursor='hand2')
        senha_button.pack(side='left', padx=(5, 0), ipady=4)
        
        # Problema de segurança
        security_var = tk.BooleanVar()
        security_check = tk.Checkbutton(form_frame, 
                                        text="Tenho um problema de segurança",
                                        variable=security_var,
                                        bg='white', fg='#666666',
                                        font=('Arial', 9),
                                        cursor='hand2')
        security_check.pack(anchor='w', pady=(0, 5))
        
        # Link de ajuda
        help_label = tk.Label(form_frame, text="Preciso de ajuda",
                             font=('Arial', 9, 'underline'),
                             bg='white', fg='#0066cc',
                             cursor='hand2')
        help_label.pack(anchor='w', pady=(0, 20))
        help_label.bind('<Button-1>', lambda e: messagebox.showinfo("Ajuda", "Entre em contato com suporte@paggo.com"))
        
        # Função de login
        def login():
            email = email_entry.get().strip()
            senha = senha_entry.get()
            
            if not email or not senha:
                messagebox.showwarning("Campos obrigatórios", "Digite e-mail e senha!")
                return
            
            success, message = self.sistema.fazer_login(email, senha)
            messagebox.showinfo("Login", message)
            if success:
                self.show_main()
        
        # Botão Continuar
        continuar_btn = tk.Button(main_frame, text="Continuar",
                                  command=login,
                                  bg='#0066cc', fg='white',
                                  font=('Arial', 12, 'bold'),
                                  width=20, height=2,
                                  relief='flat', cursor='hand2')
        continuar_btn.pack(pady=10)
        continuar_btn.bind('<Enter>', lambda e: continuar_btn.config(bg='#0052a3'))
        continuar_btn.bind('<Leave>', lambda e: continuar_btn.config(bg='#0066cc'))
        
        # Link para criar conta
        criar_label = tk.Label(main_frame, text="Criar conta",
                               font=('Arial', 10, 'bold'),
                               bg='white', fg='#0066cc',
                               cursor='hand2')
        criar_label.pack(pady=10)
        criar_label.bind('<Button-1>', lambda e: self.show_cadastro())
        criar_label.bind('<Enter>', lambda e: criar_label.config(fg='#0052a3'))
        criar_label.bind('<Leave>', lambda e: criar_label.config(fg='#0066cc'))
        
        # Separador
        separator_frame = tk.Frame(main_frame, bg='white')
        separator_frame.pack(pady=20, fill='x')
        
        separator_left = tk.Frame(separator_frame, height=1, width=80, bg='#cccccc')
        separator_left.pack(side='left', padx=(0, 10))
        
        or_label = tk.Label(separator_frame, text="ou", bg='white', fg='#666666')
        or_label.pack(side='left')
        
        separator_right = tk.Frame(separator_frame, height=1, width=80, bg='#cccccc')
        separator_right.pack(side='left', padx=(10, 0))
        
        # Login com Google
        google_btn = tk.Button(main_frame, text="Fazer login com Google",
                               bg='white', fg='#333333',
                               font=('Arial', 10),
                               width=20, height=2,
                               relief='solid', borderwidth=1,
                               cursor='hand2')
        google_btn.pack(pady=5)
        
        # Link voltar
        voltar_label = tk.Label(main_frame, text="← Voltar",
                                font=('Arial', 9),
                                bg='white', fg='#0066cc',
                                cursor='hand2')
        voltar_label.pack(pady=15)
        voltar_label.bind('<Button-1>', lambda e: self.show_main())
        voltar_label.bind('<Enter>', lambda e: voltar_label.config(fg='#0052a3'))
        voltar_label.bind('<Leave>', lambda e: voltar_label.config(fg='#0066cc'))

def main():
    root = tk.Tk()
    app = PaggoApp(root)
    root.mainloop()

if __name__ == "__main__":
    main()