from tkinter import *
from tkinter import ttk

root = Tk()

class Aplication():
    def __init__(self):
        self.root = root
        self.criar_biblioteca_completa() 
        self.tela()
        self.frames_da_tela()
        self.widgets_frame1()
        root.mainloop()

    def criar_biblioteca_completa(self):
        # Espessuras comerciais (mm)
        espessuras = [2.00, 2.25, 2.65, 3.00, 3.35, 3.75, 4.25, 4.75, 6.30]
        
        # Dicionário Base: "Familia": { "Medidas Base (bw, bf, D)": [lista de medidas] }
        # bw = Altura da Alma
        # bf = Largura da Mesa (ou topo do cartola)
        # D  = Enrijecedor (ou abas do cartola)
        
        bases = {
            # --- PERFIL U SIMPLES (U) ---
            "U Simples": [
                [50, 25, 0], [75, 40, 0], [100, 50, 0], [127, 50, 0],
                [150, 60, 0], [200, 75, 0], [250, 85, 0], [300, 100, 0]
            ],
            # --- PERFIL U ENRIJECIDO (Ue) ---
            "U Enrijecido": [
                [50, 25, 10], [75, 40, 15], [100, 50, 17], [127, 50, 17],
                [150, 60, 20], [200, 75, 25], [250, 85, 25], [300, 100, 30]
            ],
            # --- PERFIL Z ENRIJECIDO (Ze) ---
            # Geralmente segue as mesmas bitolas do Ue
            "Perfil Z": [
                [100, 50, 17], [127, 50, 17], [150, 60, 20],
                [200, 75, 25], [250, 85, 25], [300, 100, 30]
            ],
            # --- PERFIL CARTOLA (Cr) ---
            # bf = Mesa Superior, D = Abas inferiores
            "Perfil Cartola": [
                [50, 25, 15], [75, 40, 15], [100, 50, 20], 
                [100, 40, 17], [120, 60, 20]
            ]
        }

        self.db_perfis = {}
        
        # Gerador Automático
        for familia, lista_medidas in bases.items():
            for medidas in lista_medidas:
                bw, bf, D = medidas
                
                # Define o prefixo do nome (Ex: "Ue", "Cr")
                prefixo = ""
                if familia == "U Simples": prefixo = "U"
                elif familia == "U Enrijecido": prefixo = "Ue"
                elif familia == "Perfil Z": prefixo = "Ze"
                elif familia == "Perfil Cartola": prefixo = "Cr"

                for t in espessuras:
                    # Formata o nome: "Ue 150 x 60 x 20  #3.00mm"
                    if D > 0:
                        nome = f"{prefixo} {bw}x{bf}x{D} #{t:.2f}mm"
                    else:
                        nome = f"{prefixo} {bw}x{bf} #{t:.2f}mm"
                    
                    self.db_perfis[nome] = {"familia": familia, "bw": bw, "bf": bf, "D": D, "t": t}

    def tela(self):
        self.root.title("Biblioteca NBR 6355 Completa")
        self.root.configure(background='#1e3743')
        self.root.geometry("800x550")
        self.root.resizable(True, True)

    def frames_da_tela(self):
        self.frame_1 = Frame(self.root, bd=4, bg='#dfe3ee', highlightbackground='#759fe6', highlightthickness=3)
        self.frame_1.place(relx=0.01, rely=0.02, relwidth=0.48, relheight=0.96)

        self.frame_2 = Frame(self.root, bd=4, bg='#dfe3ee', highlightbackground='#759fe6', highlightthickness=3)
        self.frame_2.place(relx=0.51, rely=0.02, relwidth=0.48, relheight=0.96)

    def filtrar_lista(self, event=None):
        # Essa função atualiza a lista de perfis baseada na Família escolhida
        familia_sel = self.combo_familia.get()
        
        # Filtra as chaves do dicionário que pertencem àquela família
        perfis_filtrados = [nome for nome, dados in self.db_perfis.items() if dados["familia"] == familia_sel]
        
        # Atualiza a segunda Combobox
        self.combo_perfil['values'] = perfis_filtrados
        if perfis_filtrados:
            self.combo_perfil.current(0)
            self.preencher_campos(None) # Já preenche o primeiro

    def preencher_campos(self, event):
        nome = self.combo_perfil.get()
        if nome in self.db_perfis:
            dados = self.db_perfis[nome]
            
            # Limpa
            self.bw_entry.delete(0, END)
            self.bf_entry.delete(0, END)
            self.D_entry.delete(0, END)
            self.t_entry.delete(0, END)
            
            # Preenche
            self.bw_entry.insert(0, dados['bw'])
            self.bf_entry.insert(0, dados['bf'])
            self.D_entry.insert(0, dados['D'])
            self.t_entry.insert(0, dados['t'])

    def widgets_frame1(self):
        # 1. SELEÇÃO DE FAMÍLIA (NOVO!)
        # Ajuda a não misturar U com Z na mesma lista gigante
        Label(self.frame_1, text="Perfil", bg='#dfe3ee', font=('verdana',9,'bold')).place(relx=0.02, rely=0.05)
        
        familias = ["U Simples", "U Enrijecido", "Perfil Z", "Perfil Cartola"]
        self.combo_familia = ttk.Combobox(self.frame_1, values=familias, state="readonly")
        self.combo_familia.place(relx=0.15, rely=0.05, relwidth=0.25)
        self.combo_familia.current(1) # Começa com U Enrijecido
        self.combo_familia.bind("<<ComboboxSelected>>", self.filtrar_lista)

        # 2. SELEÇÃO DO PERFIL
        
        self.combo_perfil = ttk.Combobox(self.frame_1, state="readonly")
        self.combo_perfil.place(relx=0.42, rely=0.05, relwidth=0.55)
        self.combo_perfil.bind("<<ComboboxSelected>>", self.preencher_campos)


        ## Label Dimensões
        self.lb_dimencao = Label(self.frame_1, text='Dimensões', bg='#dfe3ee', fg='black',
                                 font=('verdana', 8, 'bold underline'))
        self.lb_dimencao.place(relx=0.01, rely=0.15)

        ## Bw
        self.lb_bw = Label(self.frame_1, text='bw:', bg='#dfe3ee', fg='black',
                           font=('verdana', 8, 'bold'))
        self.lb_bw.place(relx=0.01, rely=0.2)

        self.bw_entry = Entry(self.frame_1)
        self.bw_entry.place(relx=0.08, rely=0.2, relwidth=0.15)

        self.lb_mm1 = Label(self.frame_1, text='[mm]', bg='#dfe3ee', fg='black',
                           font=('verdana', 8, 'bold'))
        self.lb_mm1.place(relx=0.24, rely=0.2) 

        ## Bf
        self.lb_bf = Label(self.frame_1, text='bf:', bg='#dfe3ee', fg='black',
                           font=('verdana', 8, 'bold'))
        self.lb_bf.place(relx=0.01, rely=0.26)

        self.bf_entry = Entry(self.frame_1)
        self.bf_entry.place(relx=0.08, rely=0.26, relwidth=0.15)

        self.lb_mm2 = Label(self.frame_1, text='[mm]', bg='#dfe3ee', fg='black',
                           font=('verdana', 8, 'bold'))
        self.lb_mm2.place(relx=0.24, rely=0.26)


        # D (Enrijecedor)
        Label(self.frame_1, text='D:', bg='#dfe3ee', font=('verdana',9, 'bold ')).place(relx=0.01, rely=0.38)
        self.D_entry = Entry(self.frame_1)
        self.D_entry.place(relx=0.08, rely=0.38, relwidth=0.15)
        Label(self.frame_1, text='[mm]', bg='#dfe3ee', font=('verdana', 8, 'bold')).place(relx=0.24, rely=0.38)

        ## t
        self.lb_t = Label(self.frame_1, text='t:', bg='#dfe3ee', fg='black',
                           font=('verdana', 8, 'bold'))
        self.lb_t.place(relx=0.01, rely=0.32)

        self.t_entry = Entry(self.frame_1)
        self.t_entry.place(relx=0.08, rely=0.32, relwidth=0.15)

        self.lb_mm3 = Label(self.frame_1, text='[mm]', bg='#dfe3ee', fg='black',
                           font=('verdana', 8, 'bold'))
        self.lb_mm3.place(relx=0.24, rely=0.32)


        # Inicializa a lista
        self.filtrar_lista()

Aplication()