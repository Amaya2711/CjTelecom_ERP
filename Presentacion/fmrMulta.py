@fmr_multa.route('/autocomplete_ubigeo')
@login_required
def autocomplete_ubigeo():
    term = request.args.get('term', '', type=str)
    results = db.session.query(vMulta.NombreUbigeo).filter(vMulta.NombreUbigeo.ilike(f"%{term}%")).distinct().limit(20).all()
    data = [{"id": nombre[0], "text": nombre[0]} for nombre in results]
    return {"results": data}
from flask import Blueprint, render_template, request, redirect, url_for, flash
from flask_login import login_required, current_user
from .models import db, vMulta

fmr_multa = Blueprint('fmr_multa', __name__)

@fmr_multa.route('/multa', methods=['GET', 'POST'])
@login_required
def multa_dashboard():
    # Mostrar la consulta SQL generada por SQLAlchemy para depuración
    grid_stmt = db.session.query(
        vMulta.CodUbigeo, vMulta.NombreUbigeo, vMulta.IdLugar, vMulta.Lugar,
        vMulta.FecEmision, vMulta.FecRecepcion, vMulta.IdTipDoc, vMulta.Tipo_Documento,
        vMulta.IdCriticidad, vMulta.Criticidad, vMulta.IdDirigido, vMulta.Empleado,
        vMulta.IdCliente, vMulta.Cliente, vMulta.IdMedio, vMulta.Medio,
        vMulta.IdRecibido, vMulta.Recibido, vMulta.Motivo, vMulta.Observacion
    )
    print(f"[DEBUG] SQL: {str(grid_stmt.statement.compile(compile_kwargs={'literal_binds': True}))}")
    grid_query = grid_stmt.all()
    grid_data = [dict(row._mapping) for row in grid_query]
    print(f"[DEBUG] grid_data: {grid_data}")
    # Cargar combos usando vMulta
    entidades = db.session.query(vMulta.NombreUbigeo).distinct().all()
    lugares = db.session.query(vMulta.IdLugar, vMulta.Lugar).distinct().all()
    tipos_doc = db.session.query(vMulta.IdTipDoc, vMulta.Tipo_Documento).distinct().all()
    criticidades = db.session.query(vMulta.IdCriticidad, vMulta.Criticidad).distinct().all()
    dirigidos = db.session.query(vMulta.IdDirigido, vMulta.Empleado).distinct().all()
    clientes = db.session.query(vMulta.IdCliente, vMulta.Cliente).distinct().all()
    medios = db.session.query(vMulta.IdMedio, vMulta.Medio).distinct().all()
    recibidos = db.session.query(vMulta.IdRecibido, vMulta.Recibido).distinct().all()
    if request.method == 'POST':
        # Aquí se procesará el registro de la multa en CabMulta y DetalleMulta
        flash('Funcionalidad de registro en desarrollo.', 'info')
        return redirect(url_for('fmr_multa.multa_dashboard'))

    # Obtener datos de la vista vMulta para el grid

    grid_query = db.session.query(
        vMulta.CodUbigeo, vMulta.NombreUbigeo, vMulta.IdLugar, vMulta.Lugar,
        vMulta.FecEmision, vMulta.FecRecepcion, vMulta.IdTipDoc, vMulta.Tipo_Documento,
        vMulta.IdCriticidad, vMulta.Criticidad, vMulta.IdDirigido, vMulta.Empleado,
        vMulta.IdCliente, vMulta.Cliente, vMulta.IdMedio, vMulta.Medio,
        vMulta.IdRecibido, vMulta.Recibido, vMulta.Motivo, vMulta.Observacion
    ).all()
    grid_data = [dict(row._mapping) for row in grid_query]
    print(f"[DEBUG] grid_data: {grid_data}")

    return render_template('fmr_multa.html',
        entidades=entidades,
        lugares=lugares,
        tipos_doc=tipos_doc,
        criticidades=criticidades,
        dirigidos=dirigidos,
        clientes=clientes,
        medios=medios,
        recibidos=recibidos,
        grid_data=grid_data
    )
