import os
import shutil

def organizar_diretorio(caminho):
    categorias = {
        "Imagens": [".jpg", ".jpeg", ".png", ".gif", ".bmp", ".tiff"],
        "Vídeos": [".mp4", ".mov", ".avi", ".mkv", ".wmv"],
        "Documentos": [".pdf", ".docx", ".doc", ".txt", ".pptx", ".xlsx", ".odt"],
        "Música": [".mp3", ".wav", ".ogg", ".flac"],
        "Arquivos": [".zip", ".rar", ".7z", ".tar", ".gz"],
    }

    for categoria in categorias:
        pasta_categoria = os.path.join(caminho, categoria)
        if not os.path.exists(pasta_categoria):
            os.makedirs(pasta_categoria)

    pasta_outros = os.path.join(caminho, "Outros")
    if not os.path.exists(pasta_outros):
        os.makedirs(pasta_outros)

    for item in os.listdir(caminho):
        caminho_item = os.path.join(caminho, item)
        if os.path.isdir(caminho_item) and item in list(categorias.keys()) + ["Outros"]:
            continue

        if os.path.isfile(caminho_item):
            ext = os.path.splitext(item)[1].lower()
            movido = False

            for categoria, extensoes in categorias.items():
                if ext in extensoes:
                    destino = os.path.join(caminho, categoria, item)
                    shutil.move(caminho_item, destino)
                    print(f"Movendo '{item}' para '{categoria}'")
                    movido = True
                    break

            if not movido:
                destino = os.path.join(caminho, "Outros", item)
                shutil.move(caminho_item, destino)
                print(f"Movendo '{item}' para 'Outros'")

def main():
    print("=== Organizador de Ficheiros ===")
    caminho = input("Informe o caminho completo do diretório que deseja organizar: ").strip()

    if not os.path.isdir(caminho):
        print("Diretório inválido! Verifique e tente novamente.")
        return

    organizar_diretorio(caminho)
    print("Organização concluída!")

if __name__ == "__main__":
    main()
