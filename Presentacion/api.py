from flask import Blueprint, request, jsonify
from .models import db, vMulta
from sqlalchemy import or_

bp_api = Blueprint('api', __name__)

@bp_api.route('/api/entidades', methods=['GET'])
def api_entidades():
    q = request.args.get('q', '', type=str)
    query = db.session.query(vMulta.CodUbigeo, vMulta.NombreUbigeo).distinct()
    if q:
        query = query.filter(vMulta.NombreUbigeo.ilike(f"%{q}%"))
        entidades = query.all()
    else:
        entidades = query.limit(50).all()  # Limitar a 50 para evitar sobrecarga
    return jsonify([
        {'cod': cod, 'nombre': nombre} for cod, nombre in entidades
    ])
