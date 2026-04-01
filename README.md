# TC Manual para ARCA (guvens_manual_tc_arca)

Módulo Odoo 17 que corrige el tipo de cambio (MonCotiz) enviado a ARCA al validar facturas en moneda extranjera.

## Problema

Cuando se crea un presupuesto en USD con un tipo de cambio manual (campo `manual_currency_rate`), ese TC se transfiere a la factura. Sin embargo, al validar la factura y enviarla a ARCA via WebService (WSFEv1), Odoo envía como MonCotiz la **tasa global** de `res.currency` en vez del TC manual del presupuesto.

Esto causa que:
- El cliente vea en ARCA un TC distinto al pactado en el presupuesto
- El campo `l10n_ar_currency_rate` de la factura no coincida con `manual_currency_rate`
- El MonCotiz en el XML request enviado a ARCA sea incorrecto

### Ejemplo real

| Campo | Valor |
|---|---|
| `manual_currency_rate` (TC del presupuesto) | 1394 |
| `l10n_ar_currency_rate` (TC enviado a ARCA) | 1440 |
| MonCotiz en XML request | 1440 |

## Solución

Este módulo intercepta el proceso de validación de facturas (`action_post`) y fuerza que `l10n_ar_currency_rate` tome el valor de `manual_currency_rate` cuando existe, **antes y después** de que los módulos EDI generen el request a ARCA.

También intercepta escrituras al campo `l10n_ar_currency_rate` para evitar que otros módulos lo sobreescriban con la tasa global.

## Compatibilidad

- Odoo 17 Enterprise
- `l10n_ar_edi` (módulo oficial de Odoo Enterprise para facturación electrónica Argentina)
- `l10n_ar_afipws_fe` (módulo de a2systems para facturación electrónica)

## Validación ARCA

Según el manual del desarrollador de ARCA (v4.0), la validación del MonCotiz es:

- **Código 10038** (excluyente): MonCotiz es obligatorio y debe ser > 0. Si se indica pago en misma moneda extranjera (`CanMisMonExt=S`), debe coincidir exactamente con la cotización de ARCA.
- **Código 10119** (no excluyente): El TC no puede ser inferior al 2% ni superior al 400% de la cotización oficial de ARCA.

El TC manual del presupuesto normalmente cae dentro del rango permitido (2%-400%), por lo que ARCA lo acepta sin problemas.

## Instalación

1. Copiar el módulo en el directorio de addons
2. Actualizar la lista de módulos
3. Instalar "TC Manual para ARCA"

## Dependencias

- `l10n_ar_edi`

## Licencia

LGPL-3
