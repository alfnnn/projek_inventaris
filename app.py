import os
from datetime import datetime
from flask import Flask, render_template, request, redirect, url_for, flash
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager, UserMixin, login_user, logout_user, login_required, current_user
from werkzeug.security import generate_password_hash, check_password_hash

# --- Konfigurasi Aplikasi ---
basedir = os.path.abspath(os.path.dirname(__file__))
app = Flask(__name__)
app.secret_key = "inventaris_gudang_2025"

# --- Custom Jinja2 Filter untuk tanggal ---
@app.template_filter('datetime')
def format_datetime(value, format='%d/%m/%Y %H:%M'):
    """Format datetime untuk template"""
    if isinstance(value, str):
        return value
    return value.strftime(format) if value else ''

# --- Context Processor untuk menambahkan variabel global ke semua template ---
@app.context_processor
def inject_now():
    return {'current_time': datetime.now()}

# --- Konfigurasi Database ---
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///' + os.path.join(basedir, 'inventaris.db')
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db = SQLAlchemy(app)

# --- Setup Flask-Login ---
login_manager = LoginManager()
login_manager.init_app(app)
login_manager.login_view = 'login'
login_manager.login_message = 'Silakan login terlebih dahulu'
login_manager.login_message_category = 'warning'

@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))

# --- Model Database ---
# Model User untuk Authentication
class User(db.Model, UserMixin):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    password = db.Column(db.String(200), nullable=False)
    nama_lengkap = db.Column(db.String(100), nullable=False)
    role = db.Column(db.String(20), default='user')  # 'admin' atau 'user'
    
    def set_password(self, password):
        self.password = generate_password_hash(password)
    
    def check_password(self, password):
        return check_password_hash(self.password, password)
    
    def __repr__(self):
        return f"<User {self.username}>"

# Model Barang untuk Inventaris
class Barang(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    nama_barang = db.Column(db.String(100), nullable=False)
    kategori = db.Column(db.String(50), nullable=False)
    jumlah = db.Column(db.Integer, nullable=False)
    status = db.Column(db.String(50), nullable=False, default="Baik")

    def __repr__(self):
        return f"<Barang {self.nama_barang}>"

# --- AUTHENTICATION ROUTES ---
# Route Login
@app.route('/login', methods=['GET', 'POST'])
def login():
    if current_user.is_authenticated:
        return redirect(url_for('index'))
    
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        
        user = User.query.filter_by(username=username).first()
        
        if user and user.check_password(password):
            login_user(user)
            flash(f'Selamat datang, {user.nama_lengkap}!', 'success')
            next_page = request.args.get('next')
            return redirect(next_page) if next_page else redirect(url_for('index'))
        else:
            flash('Username atau password salah!', 'danger')
    
    return render_template('login.html')

# Route Logout
@app.route('/logout')
@login_required
def logout():
    logout_user()
    flash('Anda telah logout', 'info')
    return redirect(url_for('login'))

# Route Register
@app.route('/register', methods=['GET', 'POST'])
def register():
    if current_user.is_authenticated:
        return redirect(url_for('index'))
    
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        nama_lengkap = request.form['nama_lengkap']
        
        # Cek username sudah ada
        if User.query.filter_by(username=username).first():
            flash('Username sudah digunakan!', 'danger')
            return redirect(url_for('register'))
        
        # Buat user baru
        user = User(username=username, nama_lengkap=nama_lengkap)
        user.set_password(password)
        db.session.add(user)
        db.session.commit()
        
        flash('Registrasi berhasil! Silakan login.', 'success')
        return redirect(url_for('login'))
    
    return render_template('register.html')

# --- CRUD ROUTES (Protected) ---
# (R) Read
@app.route('/')
@login_required
def index():
    semua_barang = Barang.query.order_by(Barang.id).all()
    return render_template('index.html', barang=semua_barang)

# (C) Create
@app.route('/tambah', methods=['GET', 'POST'])
@login_required
def tambah():
    if request.method == 'POST':
        try:
            nama = request.form['nama_barang']
            kategori = request.form['kategori']
            jumlah = int(request.form['jumlah'])
            status = request.form['status']

            barang_baru = Barang(
                nama_barang=nama,
                kategori=kategori,
                jumlah=jumlah,
                status=status
            )
            db.session.add(barang_baru)
            db.session.commit()
            flash('Barang berhasil ditambahkan!', 'success')
            return redirect(url_for('index'))
        except Exception as e:
            flash(f'Terjadi kesalahan: {e}', 'danger')
            return redirect(url_for('tambah'))
    return render_template('tambah.html')

# (U) Update
@app.route('/edit/<int:id>', methods=['GET', 'POST'])
@login_required
def edit(id):
    barang = Barang.query.get_or_404(id)
    if request.method == 'POST':
        try:
            barang.nama_barang = request.form['nama_barang']
            barang.kategori = request.form['kategori']
            barang.jumlah = int(request.form['jumlah'])
            barang.status = request.form['status']
            db.session.commit()
            flash('Data barang berhasil diperbarui!', 'success')
            return redirect(url_for('index'))
        except Exception as e:
            flash(f'Gagal memperbarui data: {e}', 'danger')
            return redirect(url_for('edit', id=id))
    return render_template('edit.html', barang=barang)

# (D) Delete
@app.route('/hapus/<int:id>')
@login_required
def hapus(id):
    barang = Barang.query.get_or_404(id)
    try:
        db.session.delete(barang)
        db.session.commit()
        flash('Barang berhasil dihapus!', 'warning')
        return redirect(url_for('index'))
    except Exception as e:
        flash(f'Terjadi kesalahan: {e}', 'danger')
        return redirect(url_for('index'))

# --- Jalankan Aplikasi ---
if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run(debug=True)
