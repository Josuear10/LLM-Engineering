from bs4 import BeautifulSoup
import requests

headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/117.0.0.0 Safari/537.36"
}

def fetch_website_contents(url):
    #Retorna el titulo y contenido del sitio web en la URL dada; se trunca a 2,000 caracteres como un límite.
    response = requests.get(url, headers=headers, timeout=10) #Descarga el contenido del sitio web.
    soup = BeautifulSoup(response.content, "html.parser") #Parsea el contenido HTML del sitio web.
    title = (soup.title.string if soup.title else None) or "No title found" #Extrae el título de la página web; si no hay título, retorna "No title found".
    if soup.body: #Si hay un body en el HTML, extrae el texto del body; si no hay body, retorna un string vacío.
        for irrelevant in soup.body(["script", "style", "img", "input"]):
            irrelevant.decompose()
        text = soup.body.get_text(separator="\n", strip=True)
    else:
        text = ""
    return (title + "\n\n" + text)[:2_000]


def fetch_website_links(url):
    #Retorna los links del sitio web en la URL dada. Nota: esto es ineficiente ya que estamos parseando dos veces, pero se hace para mantener el código simple.
    response = requests.get(url, headers=headers, timeout=10) #Descarga el contenido del sitio web.
    soup = BeautifulSoup(response.content, "html.parser") #Parsea el contenido HTML del sitio web.
    links = [link.get("href") for link in soup.find_all("a")] #Extrae todos los links de la página web.
    return [link for link in links if link] #Filtra los links nulos y retorna la lista de links.