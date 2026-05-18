# EletroSilva OS

MVP em Django para gestão de assistência técnica em refrigeração residencial, com foco mobile-first e PWA instalável.

## Executar localmente

1. Na raiz do workspace, garanta que o ambiente virtual exista:

```powershell
python -m venv .venv
```

2. Instale dependências:

```powershell
.\.venv\Scripts\python -c "from pip._internal.cli.main import main; import sys; sys.exit(main(['install','--no-compile','-r','eletrosilva\\requirements.txt']))"
```

3. Aplique migrações:

```powershell
cd .\eletrosilva
..\.venv\Scripts\python manage.py migrate
```

4. Suba o servidor:

```powershell
..\.venv\Scripts\python manage.py runserver 0.0.0.0:8000
```

## Acesso local

- Sistema: `http://127.0.0.1:8000/`
- Login: `http://127.0.0.1:8000/entrar/`
- Admin: `http://127.0.0.1:8000/admin/`

## Superusuário local

- Usuário: `admin`
- E-mail: `admin@eletrosilva.local`
- Senha: `Admin123!2026`

## Testes

```powershell
cd .\eletrosilva
..\.venv\Scripts\python manage.py test
```

## Teste no celular

1. Descubra o IP local da máquina no Wi-Fi.
2. Suba o servidor com `0.0.0.0:8000`.
3. No celular, abra `http://SEU_IP:8000/`.
4. Após abrir no Chrome Android, use a opção de instalar aplicativo.
