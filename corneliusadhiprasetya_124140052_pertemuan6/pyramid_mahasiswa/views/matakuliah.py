from pyramid.httpexceptions import HTTPBadRequest, HTTPConflict, HTTPNotFound
from sqlalchemy.exc import IntegrityError

from ..models import Matakuliah


def _payload(request, partial=False):
    try:
        data = request.json_body
    except (ValueError, TypeError):
        raise HTTPBadRequest(json_body={"error": "Body harus berupa JSON yang valid."})
    if not isinstance(data, dict):
        raise HTTPBadRequest(json_body={"error": "Body JSON harus berupa object."})
    required = ("kode_mk", "nama_mk", "sks", "semester")
    missing = [key for key in required if key not in data or data[key] is None or data[key] == ""]
    if missing and not partial:
        raise HTTPBadRequest(json_body={"error": "Field wajib belum lengkap.", "missing": missing})
    values = {key: data[key] for key in required if key in data}
    for key in ("kode_mk", "nama_mk"):
        if key in values and (not isinstance(values[key], str) or not values[key].strip()):
            raise HTTPBadRequest(json_body={"error": f"{key} harus berupa teks yang tidak kosong."})
        if key in values:
            values[key] = values[key].strip()
    for key in ("sks", "semester"):
        if key in values and (isinstance(values[key], bool) or not isinstance(values[key], int) or values[key] <= 0):
            raise HTTPBadRequest(json_body={"error": f"{key} harus berupa bilangan bulat positif."})
    return values


def list_matakuliah(request):
    rows = request.dbsession.query(Matakuliah).order_by(Matakuliah.id).all()
    return [row.to_dict() for row in rows]


def get_matakuliah(request):
    row = request.dbsession.get(Matakuliah, request.matchdict["id"])
    if row is None:
        raise HTTPNotFound(json_body={"error": "Matakuliah tidak ditemukan."})
    return row.to_dict()


def create_matakuliah(request):
    values = _payload(request)
    row = Matakuliah(**values)
    request.dbsession.add(row)
    try:
        request.dbsession.flush()
    except IntegrityError as exc:
        request.dbsession.rollback()
        if "unique" in str(exc).lower() or "duplicate" in str(exc).lower():
            raise HTTPConflict(json_body={"error": "kode_mk sudah digunakan."})
        raise
    return row.to_dict()


def update_matakuliah(request):
    row = request.dbsession.get(Matakuliah, request.matchdict["id"])
    if row is None:
        raise HTTPNotFound(json_body={"error": "Matakuliah tidak ditemukan."})
    values = _payload(request)
    for key, value in values.items():
        setattr(row, key, value)
    try:
        request.dbsession.flush()
    except IntegrityError as exc:
        request.dbsession.rollback()
        if "unique" in str(exc).lower() or "duplicate" in str(exc).lower():
            raise HTTPConflict(json_body={"error": "kode_mk sudah digunakan."})
        raise
    return row.to_dict()


def delete_matakuliah(request):
    row = request.dbsession.get(Matakuliah, request.matchdict["id"])
    if row is None:
        raise HTTPNotFound(json_body={"error": "Matakuliah tidak ditemukan."})
    request.dbsession.delete(row)
    return {"message": "Matakuliah berhasil dihapus."}
