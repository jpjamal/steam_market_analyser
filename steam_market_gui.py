import customtkinter as ctk
import tkinter as tk
from tkinter import messagebox
import threading
import os
from steam_market_collector import SteamMarketCollector
from steam_market_analyzer import SteamMarketAnalyzer

class SteamMarketGUI:
    def __init__(self):
        self.root = ctk.CTk()
        self.root.title("Steam Market Analyzer")
        self.root.geometry("1200x800")
        
        # Configurar tema
        ctk.set_appearance_mode("dark")
        ctk.set_default_color_theme("blue")
        
        self.collector = SteamMarketCollector()
        self.analyzer = None
        self.use_ai = False
        
        self.setup_ui()
        
    def setup_ui(self):
        # Frame principal
        main_frame = ctk.CTkFrame(self.root)
        main_frame.pack(fill="both", expand=True, padx=20, pady=20)
        
        # Título
        title_label = ctk.CTkLabel(main_frame, text="Steam Market Analyzer", 
                                   font=ctk.CTkFont(size=24, weight="bold"))
        title_label.pack(pady=20)
        
        # Frame de configurações
        config_frame = ctk.CTkFrame(main_frame)
        config_frame.pack(fill="x", padx=20, pady=10)
        
        # Configuração de páginas
        pages_label = ctk.CTkLabel(config_frame, text="Número de páginas para coletar:")
        pages_label.pack(side="left", padx=10)
        
        self.pages_var = ctk.StringVar(value="5")
        pages_entry = ctk.CTkEntry(config_frame, textvariable=self.pages_var, width=100)
        pages_entry.pack(side="left", padx=10)
        
        # Switch para IA
        self.ai_switch = ctk.CTkSwitch(config_frame, text="Usar IA (Gemini)", 
                                       command=self.toggle_ai)
        self.ai_switch.pack(side="right", padx=10)
        
        # Botões de ação
        buttons_frame = ctk.CTkFrame(main_frame)
        buttons_frame.pack(fill="x", padx=20, pady=10)
        
        collect_btn = ctk.CTkButton(buttons_frame, text="Coletar Dados", 
                                    command=self.start_collection)
        collect_btn.pack(side="left", padx=10)
        
        analyze_btn = ctk.CTkButton(buttons_frame, text="Analisar Dados", 
                                    command=self.start_analysis)
        analyze_btn.pack(side="left", padx=10)
        
        clear_btn = ctk.CTkButton(buttons_frame, text="Limpar Resultados", 
                                  command=self.clear_results)
        clear_btn.pack(side="left", padx=10)
        
        # Barra de progresso
        self.progress_bar = ctk.CTkProgressBar(main_frame)
        self.progress_bar.pack(fill="x", padx=20, pady=10)
        self.progress_bar.set(0)
        
        # Status
        self.status_label = ctk.CTkLabel(main_frame, text="Pronto para coletar dados")
        self.status_label.pack(pady=5)
        
        # Área de resultados com abas usando CTkTabview
        self.tabview = ctk.CTkTabview(main_frame)
        self.tabview.pack(fill="both", expand=True, padx=20, pady=10)
        
        # Criar abas
        self.tabview.add("Potenciais Investimentos")
        self.tabview.add("Alto Valor")
        self.tabview.add("Relatório IA")
        
        # Frames scrolláveis para cada aba
        self.investments_frame = ctk.CTkScrollableFrame(self.tabview.tab("Potenciais Investimentos"))
        self.investments_frame.pack(fill="both", expand=True)
        
        self.high_value_frame = ctk.CTkScrollableFrame(self.tabview.tab("Alto Valor"))
        self.high_value_frame.pack(fill="both", expand=True)
        
        self.ai_report_frame = ctk.CTkScrollableFrame(self.tabview.tab("Relatório IA"))
        self.ai_report_frame.pack(fill="both", expand=True)
        
    def toggle_ai(self):
        self.use_ai = self.ai_switch.get()
        if self.use_ai:
            api_key = os.getenv("GEMINI_API_KEY")
            if not api_key:
                messagebox.showwarning("Aviso", "API Key do Gemini não encontrada. Defina a variável de ambiente GEMINI_API_KEY.")
                self.ai_switch.deselect()
                self.use_ai = False
        
    def start_collection(self):
        def collect_data():
            try:
                self.progress_bar.set(0.1)
                self.status_label.configure(text="Coletando dados...")
                
                num_pages = int(self.pages_var.get())
                self.progress_bar.set(0.3)
                
                collected_skins = self.collector.collect_data(num_pages=num_pages, delay=3)
                self.progress_bar.set(1.0)
                
                self.status_label.configure(text=f"Dados coletados: {len(collected_skins)} skins")
                messagebox.showinfo("Sucesso", f"Coletados dados de {len(collected_skins)} skins!")
                
            except Exception as e:
                self.status_label.configure(text="Erro na coleta")
                messagebox.showerror("Erro", f"Erro ao coletar dados: {e}")
            finally:
                self.progress_bar.set(0)
        
        threading.Thread(target=collect_data, daemon=True).start()
    
    def start_analysis(self):
        def analyze_data():
            try:
                self.progress_bar.set(0.1)
                self.status_label.configure(text="Analisando dados...")
                
                api_key = os.getenv("GEMINI_API_KEY") if self.use_ai else None
                self.analyzer = SteamMarketAnalyzer(use_ai=self.use_ai, api_key=api_key)
                
                self.progress_bar.set(0.3)
                
                # Análise de investimentos
                investments = self.analyzer.find_potential_investments(min_score=10.0, min_volume=10000)
                self.display_investments(investments)
                
                self.progress_bar.set(0.6)
                
                # Análise de alto valor
                high_value = self.analyzer.find_high_value_low_price_skins(price_threshold=10.0, volume_threshold=500)
                self.display_high_value(high_value)
                
                self.progress_bar.set(0.8)
                
                # Relatório IA
                if self.use_ai and investments:
                    ai_report = self.analyzer.analyze_with_ai(investments[:5])
                    self.display_ai_report(ai_report)
                
                self.progress_bar.set(1.0)
                self.status_label.configure(text="Análise concluída")
                
            except Exception as e:
                self.status_label.configure(text="Erro na análise")
                messagebox.showerror("Erro", f"Erro ao analisar dados: {e}")
            finally:
                self.progress_bar.set(0)
        
        threading.Thread(target=analyze_data, daemon=True).start()
    
    def display_investments(self, investments):
        # Limpar frame
        for widget in self.investments_frame.winfo_children():
            widget.destroy()
        
        if not investments:
            no_data_label = ctk.CTkLabel(self.investments_frame, text="Nenhum investimento encontrado")
            no_data_label.pack(pady=20)
            return
        
        for i, skin in enumerate(investments[:20]):  # Mostrar top 20
            skin_frame = ctk.CTkFrame(self.investments_frame)
            skin_frame.pack(fill="x", padx=10, pady=5)
            
            name_label = ctk.CTkLabel(skin_frame, text=f"{i+1}. {skin['name']}", 
                                      font=ctk.CTkFont(weight="bold"))
            name_label.pack(anchor="w", padx=10, pady=2)
            
            details_label = ctk.CTkLabel(skin_frame, 
                                         text=f"Preço: ${skin['price']:.2f} | Volume: {skin['volume']:,} | Score: {skin['value_score']:.2f}")
            details_label.pack(anchor="w", padx=10, pady=2)
    
    def display_high_value(self, high_value):
        # Limpar frame
        for widget in self.high_value_frame.winfo_children():
            widget.destroy()
        
        if not high_value:
            no_data_label = ctk.CTkLabel(self.high_value_frame, text="Nenhuma skin de alto valor encontrada")
            no_data_label.pack(pady=20)
            return
        
        for i, skin in enumerate(high_value[:20]):  # Mostrar top 20
            skin_frame = ctk.CTkFrame(self.high_value_frame)
            skin_frame.pack(fill="x", padx=10, pady=5)
            
            name_label = ctk.CTkLabel(skin_frame, text=f"{i+1}. {skin['name']}", 
                                      font=ctk.CTkFont(weight="bold"))
            name_label.pack(anchor="w", padx=10, pady=2)
            
            details_label = ctk.CTkLabel(skin_frame, 
                                         text=f"Preço: ${skin['price']:.2f} | Volume: {skin['volume']:,}")
            details_label.pack(anchor="w", padx=10, pady=2)
    
    def display_ai_report(self, report):
        # Limpar frame
        for widget in self.ai_report_frame.winfo_children():
            widget.destroy()
        
        if not report or report.startswith("Erro"):
            error_label = ctk.CTkLabel(self.ai_report_frame, text=report or "Erro ao gerar relatório")
            error_label.pack(pady=20)
            return
        
        report_text = ctk.CTkTextbox(self.ai_report_frame, height=400)
        report_text.pack(fill="both", expand=True, padx=10, pady=10)
        report_text.insert("1.0", report)
        report_text.configure(state="disabled")
    
    def clear_results(self):
        for widget in self.investments_frame.winfo_children():
            widget.destroy()
        for widget in self.high_value_frame.winfo_children():
            widget.destroy()
        for widget in self.ai_report_frame.winfo_children():
            widget.destroy()
        
        self.status_label.configure(text="Resultados limpos")
    
    def run(self):
        self.root.mainloop()

if __name__ == "__main__":
    app = SteamMarketGUI()
    app.run()

