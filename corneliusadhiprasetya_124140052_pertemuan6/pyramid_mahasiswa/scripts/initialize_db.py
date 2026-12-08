from pyramid.paster import get_appsettings, setup_logging
from sqlalchemy import engine_from_config
from sqlalchemy.orm import sessionmaker

from pyramid_mahasiswa.models import Mahasiswa, Matakuliah


def main():
    import argparse

    parser = argparse.ArgumentParser(description="Seed data awal API mahasiswa dan matakuliah")
    parser.add_argument("config_uri", help="development.ini atau production.ini")
    args = parser.parse_args()
    setup_logging(args.config_uri)
    settings = get_appsettings(args.config_uri)
    engine = engine_from_config(settings, "sqlalchemy.")
    session = sessionmaker(bind=engine)()
    if session.query(Mahasiswa).count() == 0:
        session.add_all([
            Mahasiswa(nim="124140052", nama="Cornelius Adhi Prasetya", jurusan="Teknik Informatika"),
        ])
    if session.query(Matakuliah).count() == 0:
        session.add_all([
            Matakuliah(kode_mk="IF2110", nama_mk="Pemrograman Web", sks=3, semester=3),
            Matakuliah(kode_mk="IF3140", nama_mk="Basis Data", sks=4, semester=5),
            Matakuliah(kode_mk="IF2210", nama_mk="Struktur Data", sks=3, semester=4),
        ])
    session.commit()
    session.close()


if __name__ == "__main__":
    main()
