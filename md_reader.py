import argparse
import os
import re
import markdown
import subprocess
from bs4 import BeautifulSoup

def strip_markdown(md_content):
    """Converts markdown to plain text."""
    html = markdown.markdown(md_content)
    soup = BeautifulSoup(html, "html.parser")
    text = soup.get_text(separator=' ')
    text = re.sub(r'\s+', ' ', text)
    return text.strip()

def play_audio(file_path):
    """Plays the audio file using ffplay."""
    print("Reproduzindo áudio... (Pressione Ctrl+C para parar)")
    try:
        cmd = ["ffplay", "-nodisp", "-autoexit", "-loglevel", "quiet", file_path]
        subprocess.run(cmd, check=True)
    except KeyboardInterrupt:
        print("\nReprodução interrompida pelo usuário.")
    except Exception as e:
        print(f"\nErro ao reproduzir áudio: {e}")

def main():
    parser = argparse.ArgumentParser(description="Leitor de arquivos Markdown em áudio.")
    parser.add_argument("file", help="Caminho para o arquivo .md")
    # Voice options can be chosen explicitly, but --lang is supported for convenience
    parser.add_argument("--voice", default=None, help="Voz a ser usada (sobrepõe --lang)")
    parser.add_argument("--lang", default="pt", help="Idioma da leitura. Opções suportadas: pt (Português), en (Inglês), es (Espanhol), fr (Francês), de (Alemão), it (Italiano), ja (Japonês)")
    parser.add_argument("--speed", default="+30%", help="Ajuste de velocidade (ex: +30%%, -10%%, +0%%)")
    parser.add_argument("--start-line", type=int, default=1, help="Linha para começar a leitura (1-indexada)")
    args = parser.parse_args()

    # Mapeamento de vozes padrão por idioma
    voice_map = {
        "pt": "pt-BR-AntonioNeural",
        "en": "en-US-ChristopherNeural",
        "es": "es-ES-AlvaroNeural",
        "fr": "fr-FR-HenriNeural",
        "de": "de-DE-ConradNeural",
        "it": "it-IT-DiegoNeural",
        "ja": "ja-JP-KeitaNeural"
    }

    voice = args.voice
    if not voice:
        # Pega a voz do mapa, ou volta pro portugues se nao encontrar
        voice = voice_map.get(args.lang.lower()[:2], "pt-BR-AntonioNeural")

    if not os.path.isfile(args.file):
        print(f"Erro: Arquivo '{args.file}' não encontrado.")
        return

    try:
        with open(args.file, "r", encoding="utf-8") as f:
            lines = f.readlines()
            start_index = max(0, args.start_line - 1)
            content = "".join(lines[start_index:])
    except Exception as e:
        print(f"Erro ao ler o arquivo: {e}")
        return

    print("Processando texto do Markdown...")
    plain_text = strip_markdown(content)
    
    if not plain_text:
        print("Aviso: O arquivo parece estar vazio ou não contém texto legível.")
        return

    text_file = "/tmp/md_reader_text.txt"
    audio_file = "/tmp/md_reader_output.mp3"
    
    with open(text_file, "w", encoding="utf-8") as f:
        f.write(plain_text)
    
    print("Gerando áudio com voz neural (Isso pode levar alguns segundos)...")
    try:
        # Pega o caminho do executável edge-tts no mesmo venv onde esse script está rodando
        venv_dir = os.path.dirname(os.path.abspath(__file__))
        edge_tts_bin = os.path.join(venv_dir, ".venv", "bin", "edge-tts")
        
        cmd = [
            edge_tts_bin,
            "--voice", voice,
            "--rate", args.speed,
            "-f", text_file,
            "--write-media", audio_file
        ]
        subprocess.run(cmd, check=True)
    except Exception as e:
        print(f"Erro ao gerar áudio com edge-tts: {e}")
        print("Verifique sua conexão com a internet.")
        return

    # Exibe o conteúdo na tela para acompanhamento
    print("\n" + "="*50)
    print("LEITURA EM ANDAMENTO:")
    print("="*50 + "\n")
    # Imprime o texto original para manter a formatação visual (ou plain_text se preferir ler sem símbolos)
    print(content.strip())
    print("\n" + "="*50 + "\n")

    play_audio(audio_file)
    
    # Limpa os arquivos temporários
    if os.path.exists(text_file):
        os.remove(text_file)
    if os.path.exists(audio_file):
        os.remove(audio_file)

if __name__ == "__main__":
    main()
