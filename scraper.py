from bs4 import BeautifulSoup
import requests
import time

headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/117.0.0.0 Safari/537.36"
}

def download(url, retries=3, wait_seconds=20):
    #Descarga la página; si el sitio responde 429 (demasiadas solicitudes) espera y reintenta. Lanza un error si la respuesta no es exitosa.
    for attempt in range(retries + 1):
        response = requests.get(url, headers=headers, timeout=10) #Descarga el contenido del sitio web.
        if response.status_code != 429 or attempt == retries:
            break
        time.sleep(wait_seconds * (attempt + 1)) #Espera cada vez más antes de reintentar.
    response.raise_for_status() #Si la respuesta es un error (404, 429, 500...), lanza una excepción.
    return response


def fetch_website_contents(url, max_chars=2_000):
    #Retorna el titulo y contenido del sitio web en la URL dada; se trunca a max_chars caracteres (2,000 por defecto) como un límite.
    response = download(url)
    soup = BeautifulSoup(response.content, "html.parser") #Parsea el contenido HTML del sitio web.
    title = (soup.title.string if soup.title else None) or "No title found" #Extrae el título de la página web; si no hay título, retorna "No title found".
    if soup.body: #Si hay un body en el HTML, extrae el texto del body; si no hay body, retorna un string vacío.
        for irrelevant in soup.body(["script", "style", "img", "input"]):
            irrelevant.decompose()
        text = soup.body.get_text(separator="\n", strip=True)
    else:
        text = ""
    return (title + "\n\n" + text)[:max_chars]


def fetch_website_links(url):
    #Retorna los links del sitio web en la URL dada. Nota: esto es ineficiente ya que estamos parseando dos veces, pero se hace para mantener el código simple.
    response = download(url)
    soup = BeautifulSoup(response.content, "html.parser") #Parsea el contenido HTML del sitio web.
    links = [link.get("href") for link in soup.find_all("a")] #Extrae todos los links de la página web.
    return [link for link in links if link] #Filtra los links nulos y retorna la lista de links.
