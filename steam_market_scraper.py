
import requests
from bs4 import BeautifulSoup
import time
import re

def fetch_market_page(url, session):
    try:
        response = session.get(url, timeout=15)
        response.raise_for_status()
        return response.text
    except requests.exceptions.RequestException as e:
        print(f"Erro ao buscar a página {url}: {e}")
        return None

def parse_market_page(html_content):
    if not html_content:
        return []
    soup = BeautifulSoup(html_content, 'html.parser')
    skins = []
    for listing in soup.find_all('a', class_='market_listing_row_link'):
        skin_info = {}
        name_element = listing.find('span', class_='market_listing_item_name')
        if name_element:
            skin_info['name'] = name_element.text.strip()

        # Tentar extrair o preço de diferentes locais
        price_element = listing.find('span', class_='market_listing_price_with_fee')
        if not price_element:
            price_element = listing.find('span', class_='market_listing_price_without_fee')
        if not price_element:
            price_element = listing.find('span', class_='normal_price')

        if price_element:
            price_text = price_element.text.strip()
            # Usar regex para extrair o número do preço, lidando com diferentes formatos de moeda
            price_match = re.search(r'\d+[.,]\d+', price_text)
            if price_match:
                skin_info['price'] = float(price_match.group(0).replace(',', '.'))

        volume_element = listing.find('span', class_='market_listing_num_listings_qty')
        if volume_element:
            skin_info['volume'] = volume_element.text.strip().replace(',', '') # Remover vírgulas do volume

        if skin_info.get('name') and skin_info.get('price') is not None and skin_info.get('volume'):
            skins.append(skin_info)
    return skins

def main():
    session = requests.Session()
    session.headers.update({'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'})

    all_skins = []
    for i in range(0, 3): # Coletar das 3 primeiras páginas
        start_index = i * 100
        url = f"https://steamcommunity.com/market/search?q=&category_730_ItemSet%5B%5D=any&category_730_ProPlayer%5B%5D=any&category_730_StickerCapsule%5B%5D=any&category_730_TournamentTeam%5B%5D=any&category_730_Weapon%5B%5D=any&appid=730&sort_column=popular&sort_dir=desc&count=100&start={start_index}"
        
        print(f"Buscando dados de: {url}")
        html_content = fetch_market_page(url, session)
        
        if html_content:
            skins_data = parse_market_page(html_content)
            if skins_data:
                all_skins.extend(skins_data)
                print(f"Encontradas {len(skins_data)} skins na página {i+1}.")
            else:
                print(f"Nenhuma skin encontrada na página {i+1}. Verifique a estrutura HTML ou os seletores.")
        else:
            print(f"Não foi possível obter o conteúdo da página {i+1}.")
        
        time.sleep(5)

    if all_skins:
        print(f"\nTotal de skins coletadas: {len(all_skins)}")
        print("Amostra dos dados coletados:")
        for skin in all_skins[:10]: # Mostrar as 10 primeiras skins
            print(skin)

if __name__ == "__main__":
    main()


