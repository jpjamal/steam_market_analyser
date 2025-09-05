
import requests
from bs4 import BeautifulSoup
import time
import re
import json
import os

class SteamMarketCollector:
    def __init__(self, output_dir="./data"):
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
        })
        self.output_dir = output_dir
        if not os.path.exists(self.output_dir):
            os.makedirs(self.output_dir)

    def fetch_market_page(self, url):
        try:
            response = self.session.get(url, timeout=15)
            response.raise_for_status()
            return response.text
        except requests.exceptions.RequestException as e:
            print(f"Erro ao buscar a página {url}: {e}")
            return None

    def parse_market_page(self, html_content):
        if not html_content:
            return []
        soup = BeautifulSoup(html_content, 'html.parser')
        skins = []
        for listing in soup.find_all('a', class_='market_listing_row_link'):
            skin_info = {}
            name_element = listing.find('span', class_='market_listing_item_name')
            if name_element:
                skin_info['name'] = name_element.text.strip()

            price_element = listing.find('span', class_='market_listing_price_with_fee')
            if not price_element:
                price_element = listing.find('span', class_='market_listing_price_without_fee')
            if not price_element:
                price_element = listing.find('span', class_='normal_price')

            if price_element:
                price_text = price_element.text.strip()
                price_match = re.search(r'\d+[.,]\d+', price_text)
                if price_match:
                    skin_info['price'] = float(price_match.group(0).replace(',', '.'))

            volume_element = listing.find('span', class_='market_listing_num_listings_qty')
            if volume_element:
                skin_info['volume'] = int(volume_element.text.strip().replace(',', ''))

            if skin_info.get('name') and skin_info.get('price') is not None and skin_info.get('volume') is not None:
                skins.append(skin_info)
        return skins

    def collect_data(self, num_pages=3, delay=5):
        all_skins = []
        base_url = "https://steamcommunity.com/market/search?q=&category_730_ItemSet%5B%5D=any&category_730_ProPlayer%5B%5D=any&category_730_StickerCapsule%5B%5D=any&category_730_TournamentTeam%5B%5D=any&category_730_Weapon%5B%5D=any&appid=730&sort_column=popular&sort_dir=desc&count=100"

        for i in range(num_pages):
            start_index = i * 100
            url = f"{base_url}&start={start_index}"
            
            print(f"Buscando dados de: {url}")
            html_content = self.fetch_market_page(url)
            
            if html_content:
                skins_data = self.parse_market_page(html_content)
                if skins_data:
                    all_skins.extend(skins_data)
                    print(f"Encontradas {len(skins_data)} skins na página {i+1}.")
                else:
                    print(f"Nenhuma skin encontrada na página {i+1}. Verifique a estrutura HTML ou os seletores.")
            else:
                print(f"Não foi possível obter o conteúdo da página {i+1}.")
            
            time.sleep(delay)
        
        self._save_data(all_skins)
        return all_skins

    def _save_data(self, data):
        file_path = os.path.join(self.output_dir, "steam_market_data.json")
        # Garante que a lista não seja vazia para não salvar um arquivo em branco
        if not data:
            print("Nenhum dado para salvar.")
            return
        with open(file_path, 'w', encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False, indent=4)
        print(f"Dados salvos em: {file_path}")

if __name__ == "__main__":
    collector = SteamMarketCollector()
    collected_skins = collector.collect_data(num_pages=5) # Coletar dados de 5 páginas
    if collected_skins:
        print(f"\nTotal de skins coletadas: {len(collected_skins)}")
        print("Amostra dos dados coletados:")
        for skin in collected_skins[:10]:
            print(skin)


