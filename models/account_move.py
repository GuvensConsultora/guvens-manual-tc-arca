from odoo import models, api


class AccountMove(models.Model):
    _inherit = 'account.move'

    def _get_manual_currency_rate(self):
        """Retorna el TC manual si existe y la factura es en moneda extranjera."""
        self.ensure_one()
        if (self.manual_currency_rate
                and self.currency_id
                and self.company_currency_id
                and self.currency_id != self.company_currency_id):
            return self.manual_currency_rate
        return False

    def action_post(self):
        # ANTES de super: forzar l10n_ar_currency_rate con el TC manual
        # para que l10n_ar_edi y l10n_ar_afipws_fe lo usen al generar el XML
        for move in self:
            manual_rate = move._get_manual_currency_rate()
            if manual_rate:
                move.l10n_ar_currency_rate = manual_rate

        res = super().action_post()

        # DESPUÉS de super: asegurar que no haya sido sobreescrito
        for move in self:
            manual_rate = move._get_manual_currency_rate()
            if manual_rate:
                move.l10n_ar_currency_rate = manual_rate

        return res

    def write(self, vals):
        res = super().write(vals)
        # Interceptar escrituras a l10n_ar_currency_rate hechas por otros módulos
        if 'l10n_ar_currency_rate' in vals and not self.env.context.get('_skip_manual_tc'):
            for rec in self:
                manual_rate = rec._get_manual_currency_rate()
                if manual_rate and rec.l10n_ar_currency_rate != manual_rate:
                    rec.with_context(_skip_manual_tc=True).write({
                        'l10n_ar_currency_rate': manual_rate,
                    })
        return res
