from pyramid.httpexceptions import HTTPBadRequest, HTTPConflict, HTTPNotFound
from sqlalchemy.exc import IntegrityError

from ..models import Mahasiswa


def _payload(request):
    try:
        data = request.json_body
    except (ValueError, TypeError):
        raise HTTPBadRequest(json_body={"error": "Body harus berupa JSON yang valid."})
    if not isinstance(data, dict):
        raise HTTPBadRequest(json_body={"error": "Body JSON harus berupa object."})
    required = ("nim", "nama", "jurusan")
    missing = [key for key in required if not isinstance(data.get(key), str) or not data[key].strip()]
    if missing:
        raise HTTPBadRequest(json_body={"error": "Field wajib belum lengkap.", "missing": missing})
    return {key: data[key].strip() for key in required}


def list_mahasiswa(request):
    return [row.to_dict() for row in request.dbsession.query(Mahasiswa).order_by(Mahasiswa.id).all()]


def get_mahasiswa(request):
    row = request.dbsession.get(Mahasiswa, request.matchdict["id"])
    if row is None:
        raise HTTPNotFound(json_body={"error": "Mahasiswa tidak ditemukan."})
    return row.to_dict()


def _save_unique(request, row):
    request.dbsession.add(row)
    try:
        request.dbsession.flush()
    except IntegrityError as exc:
        request.dbsession.rollback()
        if "unique" in str(exc).lower() or "duplicate" in str(exc).lower():
            raise HTTPConflict(json_body={"error": "NIM sudah digunakan."})
        raise
    return row.to_dict()


def create_mahasiswa(request):
    return _save_unique(request, Mahasiswa(**_payload(request)))


def update_mahasiswa(request):
    row = request.dbsession.get(Mahasiswa, request.matchdict["id"])
    if row is None:
        raise HTTPNotFound(json_body={"error": "Mahasiswa tidak ditemukan."})
    for key, value in _payload(request).items():
        setattr(row, key, value)
    return _save_unique(request, row)


def delete_mahasiswa(request):
    row = request.dbsession.get(Mahasiswa, request.matchdict["id"])
    if row is None:
        raise HTTPNotFound(json_body={"error": "Mahasiswa tidak ditemukan."})
    request.dbsession.delete(row)
    return {"message": "Mahasiswa berhasil dihapus."}
