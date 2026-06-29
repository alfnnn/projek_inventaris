"""
Script untuk membuat user admin default
Jalankan sekali saja: python create_admin.py
"""
from app import app, db, User

def create_admin():
    with app.app_context():
        # Buat semua tabel jika belum ada
        db.create_all()
        print("✓ Database tables checked/created")
        
        # Cek apakah admin sudah ada
        admin = User.query.filter_by(username='admin').first()
        
        if admin:
            print("❌ User admin sudah ada!")
            print(f"   Username: {admin.username}")
            print(f"   Nama: {admin.nama_lengkap}")
            return
        
        # Buat user admin baru
        admin = User(
            username='admin',
            nama_lengkap='Administrator',
            role='admin'
        )
        admin.set_password('admin123')
        
        db.session.add(admin)
        db.session.commit()
        
        print("✅ User admin berhasil dibuat!")
        print("=" * 50)
        print("📋 Detail Login:")
        print("   Username: admin")
        print("   Password: admin123")
        print("=" * 50)
        print("⚠️  PENTING: Ganti password setelah login pertama!")

if __name__ == '__main__':
    create_admin()
