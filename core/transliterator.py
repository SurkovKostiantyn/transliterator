def get_translit_dict():
    """
    Returns a dictionary for hybrid transliteration (UA priority + RU support).
    Conflicts solved in favor of UA (e.g. и -> y, г -> h).
    """
    return {
        # Common / Base (using UA phonetics where overlapping)
        'а': 'a', 'б': 'b', 'в': 'v', 'г': 'h', 'д': 'd', 'е': 'e', 'ё': 'yo',
        'ж': 'zh', 'з': 'z', 'и': 'y', 'й': 'y', 'к': 'k', 'л': 'l', 'м': 'm',
        'н': 'n', 'о': 'o', 'п': 'p', 'р': 'r', 'с': 's', 'т': 't', 'у': 'u',
        'ф': 'f', 'х': 'kh', 'ц': 'ts', 'ч': 'ch', 'ш': 'sh', 'щ': 'shch',
        'ъ': '', 'ы': 'y', 'ь': '', 'э': 'e', 'ю': 'yu', 'я': 'ya',
        
        # UA Specific
        'ґ': 'g', 'є': 'ye', 'і': 'i', 'ї': 'yi',
        
        # Uppercase
        'А': 'A', 'Б': 'B', 'В': 'V', 'Г': 'H', 'Д': 'D', 'Е': 'E', 'Ё': 'Yo',
        'Ж': 'Zh', 'З': 'Z', 'И': 'Y', 'Й': 'Y', 'К': 'K', 'Л': 'L', 'М': 'M',
        'Н': 'N', 'О': 'O', 'П': 'P', 'Р': 'R', 'С': 'S', 'Т': 'T', 'У': 'U',
        'Ф': 'F', 'Х': 'Kh', 'Ц': 'Ts', 'Ч': 'Ch', 'Ш': 'Sh', 'Щ': 'Shch',
        'Ъ': '', 'Ы': 'Y', 'Ь': '', 'Э': 'E', 'Ю': 'Yu', 'Я': 'Ya',
        'Ґ': 'G', 'Є': 'Ye', 'І': 'I', 'Ї': 'Yi'
    }

def transliterate_text(text: str, space_replacement: str = '_') -> str:
    """
    Transliterates text from Cyrillic to Latin.
    Replaces spaces with `space_replacement`.
    Removes other non-alphanumeric characters (except ._-).
    """
    translit_map = get_translit_dict()
    result = []
    
    for char in text:
        if char in translit_map:
            result.append(translit_map[char])
        elif char.isspace():
            result.append(space_replacement)
        elif char.isalnum() or char in ".-_":
            # Keep latin letters, numbers, dots, dashes, underscores
            result.append(char)
        else:
            # Skip other special characters
            continue
            
    return "".join(result)
