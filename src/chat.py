import sys
from search import search_prompt

DEFAULT_NO_CONTEXT_ANSWER = """Com base nas informações disponíveis, não tenho dados suficientes para responder sua pergunta de forma precisa"""

def main():

    try:
        chain = search_prompt()
    except Exception as exec:
        print("Não foi possível iniciar o chat. Verifique os erros de incicialização. Detalhe: {exec}.")
        return

    #Pergunta via argumento
    #Ex: python src/chat.py "Pergunta"

    if len(sys.argv) > 1:
        question = " ".join(sys.argv[1:]).strip()
        if not question:
            print(DEFAULT_NO_CONTEXT_ANSWER)
            return
        answer = chain(question)
        print(answer or DEFAULT_NO_CONTEXT_ANSWER)
        return
    
    #Chat Interativo
    print("Chat iniciado. Digite sua pergunta (ou 'sair' para encerrar).")
    while True:
        try:
            question = input("> ").strip()
        except(EOFError, KeyboardInterrupt):
            print("\nEncerrando chat.")
            break
        if not question:
            continue

        if question.lower() in {"sair", "exit", "quit"}:
            print("Encerrando chat.")
            break

        answer = chain(question)
        print(answer or DEFAULT_NO_CONTEXT_ANSWER)
    

if __name__ == "__main__":
    main()