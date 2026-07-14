# BLOOMORA - PANDUAN DOCKER LENGKAP

## 1. Konsep
Docker menjalankan aplikasi Bloomora dalam container yang konsisten. Docker tidak menggantikan Amazon S3 dan EC2.

User -> Browser -> localhost:5000 -> Docker Container -> Gunicorn -> Flask -> boto3 -> Amazon S3 / Amazon EC2

## 2. Software
- Docker Desktop
- Visual Studio Code
- Browser
- Environment AWS jika fitur cloud akan diaktifkan

Python lokal tidak wajib untuk mode Docker.

## 3. Persiapan Windows
1. Install dan buka Docker Desktop.
2. Aktifkan WSL 2 jika diminta installer.
3. Tunggu Docker Engine aktif.
4. Buka terminal dan jalankan `docker --version`.
5. Jalankan `docker compose version`.

## 4. Menyiapkan project
Extract ZIP, lalu buka folder `bloomora` di VS Code. Pastikan Dockerfile, docker-compose.yml, .dockerignore, .env.example, requirements.txt, dan app.py tersedia.

## 5. Membuat .env
Copy `.env.example` menjadi `.env`.

Untuk UI tanpa AWS, biarkan AWS key, token, bucket, dan instance ID kosong. Isi `FLASK_SECRET_KEY`.

Bloomora mendukung AWS_ACCESS_KEY_ID, AWS_SECRET_ACCESS_KEY, AWS_SESSION_TOKEN, dan AWS_REGION. AWS_SESSION_TOKEN dapat dipakai untuk temporary credentials dari AWS lab.

## 6. Build dan run
Buka terminal pada folder bloomora lalu jalankan:

`docker compose up --build`

Setelah aktif, buka `http://127.0.0.1:5000`.

Docker akan mengambil Python 3.12 slim, menginstall requirements, menyalin project, menjalankan Gunicorn, dan memetakan port 5000 container ke port 5000 Windows.

## 7. Mode background
Jalankan `docker compose up --build -d`.

Cek container dengan `docker compose ps`.

Lihat log dengan `docker compose logs -f`.

## 8. Stop dan start
- Stop dan hapus container: `docker compose down`
- Stop saja: `docker compose stop`
- Jalankan kembali: `docker compose start`

## 9. Rebuild setelah edit kode
Jalankan `docker compose down`, lalu `docker compose up --build`.

## 10. Health check
Buka `http://127.0.0.1:5000/health`.

Hasil normal: `{"app":"bloomora","status":"ok"}`.

Docker Compose juga menjalankan healthcheck otomatis.

## 11. Alur environment AWS
.env -> docker-compose.yml -> Container Environment -> config.py -> services/aws_client.py -> boto3.

Jika AWS belum dikonfigurasi, Home dan editor tetap dapat dibuka. Fitur Download PNG tetap dapat digunakan. Halaman cloud menampilkan disconnected state.

## 12. Testing checklist
- Docker Desktop aktif
- docker --version berhasil
- docker compose version berhasil
- .env tersedia
- docker compose up --build berhasil
- bloomora-web aktif
- Home terbuka
- /health status ok
- Create Bouquet terbuka
- Add asset, drag, resize, rotate, layer, delete berfungsi
- Greeting card real-time
- Download PNG berhasil
- Cloud disconnected tampil aman jika AWS kosong
- S3 aktif jika credentials dan bucket valid
- EC2 aktif jika credentials dan instance ID valid

## 13. Command demo
`docker compose up -d`

`docker compose ps`

`docker compose logs --tail=30`

Buka Bloomora di browser. Setelah demo, jalankan `docker compose down`.

## 14. Troubleshooting
### Port 5000 already in use
Ubah ports pada docker-compose.yml menjadi `5001:5000`, lalu buka localhost:5001.

### Docker daemon is not running
Buka Docker Desktop dan tunggu Docker Engine aktif.

### .env not found
Copy `.env.example` menjadi `.env`.

### Container exited
Jalankan `docker compose logs` dan baca error terakhir.

### AWS credentials error
Periksa `.env`. Untuk temporary credentials, AWS_SESSION_TOKEN juga harus diisi dan belum expired.

## 15. Penjelasan presentasi
“Bloomora dikemas menggunakan Docker agar environment aplikasi konsisten dan mudah dijalankan. Container menjalankan Flask melalui Gunicorn. Docker bukan pengganti layanan AWS. Backend di dalam container tetap menggunakan boto3 untuk berkomunikasi dengan Amazon S3 sebagai cloud storage dan Amazon EC2 sebagai Cloud Studio Server.”
