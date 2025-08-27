
from flask import Blueprint, render_template, request, redirect, url_for, flash
from sqlalchemy import text
from flask_login import login_required, current_user
from .models import db, vMulta, vErp_Ubigeo

fmr_multa = Blueprint('fmr_multa', __name__)

@fmr_multa.route('/autocomplete_ubigeo')
@login_required
def autocomplete_ubigeo():
    term = request.args.get('term', '', type=str)
    results = db.session.query(vErp_Ubigeo.CodUbigeo, vErp_Ubigeo.NombreUbigeo).filter(vErp_Ubigeo.NombreUbigeo.ilike(f"%{term}%")).order_by(vErp_Ubigeo.NombreUbigeo).limit(20).all()
    data = [{"id": cod, "text": nombre} for cod, nombre in results]
    return {"results": data}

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
    entidades = []  # No pasar datos estáticos, solo AJAX
    # LUGARES: Usar tabla constante (Correlativo as idlugar, ValorIni as Lugar_Legal) donde campo='lugar_legal'
    lugares_query = db.session.execute(
        text("SELECT Correlativo as idlugar, ValorIni as Lugar_Legal FROM constante WHERE campo='lugar_legal'")
    ).fetchall()
    lugares = [(row.idlugar, row.Lugar_Legal) for row in lugares_query]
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
