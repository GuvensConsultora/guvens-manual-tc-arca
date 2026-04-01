{
    'name': 'TC Manual para ARCA',
    'version': '17.0.1.0.0',
    'category': 'Accounting/Localizations',
    'summary': 'Envía el tipo de cambio manual del presupuesto a ARCA en vez de la tasa global',
    'description': """
Corrige el envío de MonCotiz a ARCA para que use el tipo de cambio
manual (manual_currency_rate) cargado en el presupuesto/factura,
en lugar de la tasa global de res.currency.

Compatible con l10n_ar_edi (Odoo Enterprise) y l10n_ar_afipws_fe (a2systems).
    """,
    'depends': ['l10n_ar_edi'],
    'data': [],
    'installable': True,
    'auto_install': False,
    'license': 'LGPL-3',
}
