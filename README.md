### Opis

Aplikacja Angular do przydzielania biurek pracownikom. Kod frontendowy w katalogu `/frontend`, katalog `/backend` w całości wygenerowany przez Claude'a.

Wykorzystane elementy:

- formularz **logowania** na `/login` (Reactive Forms + `Validators`: hasło required + min. 5 znaków), jedno konto testowe (dane logowania ponizej)
- panel do przeciągania pracownika do wybranego biurka w wybranej sali (**Drag&Drop** z [Angular CDK](https://angular.dev/guide/drag-drop))
- komunikacja z backendem przez **REST API** (`HttpClient`)
- style z biblioteki **Bootstrap**
- dashboard (strona główna) użyciem **Bootstrapowego Grida** (klasy `row`i `col-`)
- widok biurek z użyciem **CSSowego Grida** (`display: grid`)
- **authGuard**: przekierowanie na `/login`, jeśli niezalogowany user próbuje wejść na jakikolwiek inny path
- **authInterceptor**: dokleja token (`Authorization: Bearer ...`) do każdego zapytania do API

### Jak odpalić?

Jeśli jest zainstalowany `make`:

```bash
make run
```

Jeśli nie ma `make`, ale jest `docker`:

```bash
docker compose up --build
```

Aplikacja wystartuje na `localhost:4200`, a backend na `localhost:8000` (dokumentacja API: `localhost:8000/docs`).

### Konto testowe

- login: `admin`
- hasło: `admin123`

### Live demo

Wersja live jest dostępna na: https://book-desks.vercel.app
