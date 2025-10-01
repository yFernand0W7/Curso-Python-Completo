import os

def custom_logger(level, message):
    import logging
    logger = logging.getLogger(__name__)
    if not (len(logger.handlers)):
        logging.basicConfig(level=logging.INFO)
        c_handler = logging.StreamHandler()

        caminho_pasta = r"C:\Users\User\Documents\Trilha Engenharia de Dados\Logs"
        os.makedirs(caminho_pasta, exist_ok=True)
        arquivo_log = os.path.join(caminho_pasta, 'file.log')
        
        f_handler = logging.FileHandler(arquivo_log)
        format = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')
        c_handler.setFormatter(format)
        f_handler.setFormatter(format)
        logger.addHandler(c_handler)
        logger.addHandler(f_handler)

    if level == 'debug':
        logger.debug(message)
    elif level == 'info':
        logger.info(message)
    elif level == 'warning':
        logger.warning(message)
    elif level == 'error':
        logger.error(message)
    else:
        logger.critical(message)

# custom_logger('error', 'Parâmetro errado!')

print('Inicio')
lista = [1, 2, 3]
try:
    print(lista[10])
except:
    custom_logger('error', 'indice incorreto!')