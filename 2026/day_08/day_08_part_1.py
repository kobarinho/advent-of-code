def get_password (seed: str, password_start: int, password_length: int) -> str:
    aux_seed = seed
    step = 1
    while len(aux_seed) < password_start + password_length - 1:
        aux_seed += aux_seed[step - 1:step + step - 1][::-1]
        step += 1
    return aux_seed[password_start - 1:password_start - 1 + password_length]

if __name__ == '__main__':
    print(get_password("tgvndjps",1404,16))