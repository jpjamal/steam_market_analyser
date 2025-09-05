import json
import os
import google.generativeai as genai


class SteamMarketAnalyzer:
    def __init__(self, data_dir="./data", use_ai=False, api_key=None):
        self.data_dir = data_dir
        self.data_file = os.path.join(self.data_dir, "steam_market_data.json")
        self.skins_data = self._load_data()
        self.use_ai = use_ai
        if self.use_ai and api_key:
            genai.configure(api_key=api_key)
            self.model = genai.GenerativeModel("gemini-2.0-flash")
        else:
            self.model = None

    def _load_data(self):
        if not os.path.exists(self.data_file):
            print(f"Erro: Arquivo de dados não encontrado em {self.data_file}")
            return []
        with open(self.data_file, "r", encoding="utf-8") as f:
            return json.load(f)

    def calculate_value_score(self, skin):
        price = skin.get("price", 0.0)
        volume = skin.get("volume", 0)

        if price <= 0 or volume <= 0:
            return 0

        score = (volume / price) * 0.1
        return score

    def find_potential_investments(self, min_score=10.0, min_volume=10000):
        potential_investments = []
        for skin in self.skins_data:
            if skin.get("price") and skin.get("volume"):
                score = self.calculate_value_score(skin)
                if score >= min_score and skin["volume"] >= min_volume:
                    skin["value_score"] = score
                    potential_investments.append(skin)

        potential_investments = sorted(
            potential_investments, key=lambda x: x.get("value_score", 0.0), reverse=True
        )
        return potential_investments

    def find_high_value_low_price_skins(
        self, price_threshold=10.0, volume_threshold=500
    ):
        high_value_low_price_skins = []
        for skin in self.skins_data:
            if (
                skin.get("price", 0) >= price_threshold
                and skin.get("volume", 0) >= volume_threshold
            ):
                high_value_low_price_skins.append(skin)

        high_value_low_price_skins = sorted(
            high_value_low_price_skins, key=lambda x: x.get("price", float("inf"))
        )
        return high_value_low_price_skins

    def analyze_with_ai(self, skins_list):
        if not self.use_ai or not self.model:
            return "Modo IA desativado ou API Key não fornecida."

        prompt = "Analise a seguinte lista de skins do Mercado Steam e forneça um relatório sobre seu potencial de valorização, riscos e oportunidades. Inclua insights sobre tendências e recomendações de investimento. \n\n"
        for skin in skins_list:
            prompt += f"Nome: {skin['name']}, Preço: {skin['price']:.2f}, Volume: {skin['volume']}\n"

        try:
            response = self.model.generate_content(prompt)
            return response.text
        except Exception as e:
            return f"Erro ao gerar análise com IA: {e}"


if __name__ == "__main__":
    # Para testar o modo IA, você precisará de uma API Key do Gemini
    # Substitua 'YOUR_GEMINI_API_KEY' pela sua chave real
    # api_key = os.getenv("GEMINI_API_KEY") # Ou carregue de um arquivo de configuração
    api_key = os.getenv("GEMINI_API_KEY")

    analyzer_no_ai = SteamMarketAnalyzer(use_ai=False)
    print("\n--- Análise Sem IA ---")
    investments_no_ai = analyzer_no_ai.find_potential_investments(
        min_score=10.0, min_volume=10000
    )
    if investments_no_ai:
        for skin in investments_no_ai[:5]:
            print(
                f"Nome: {skin['name']}, Preço: {skin['price']:.2f}, Volume: {skin['volume']}, Score: {skin['value_score']:.2f}"
            )
    else:
        print("Nenhuma skin com potencial de investimento encontrada sem IA.")

    # Exemplo de uso com IA (descomente e forneça uma API Key válida para testar)
    # analyzer_with_ai = SteamMarketAnalyzer(use_ai=True, api_key=api_key)
    # if investments_no_ai:
    #     ai_report = analyzer_with_ai.analyze_with_ai(investments_no_ai[:3]) # Analisar as 3 primeiras skins
    #     print("\n--- Relatório de Análise com IA ---")
    #     print(ai_report)
    # else:
    #     print("Nenhuma skin para analisar com IA.")
