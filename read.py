def read(path:str):
    songs_name = []
    with open(path,'r',encoding='utf-8') as file:
        line = file.readline()
        while line:
            songs_name.append(line.rstrip("\n"))
            line =  file.readline()
    return songs_name
