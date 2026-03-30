def print_right(text):
    # Calcula quantos espaços colocar antes do texto
    # Se 'text' tem 4 letras, 10 - 4 = 6 espaços em branco
    espacos = 10 - len(text)
    
    # Exibe os espaços seguidos da string 'text'
    print(' ' * espacos + text)

# Exemplos de uso:
print_right("PYTHON")  # "P" na col 5, "N" na col 10
print_right("SOL")     # "S" na col 8, "L" na col 10
print_right("T")       # 9 espaços e o "T" na col 10
    