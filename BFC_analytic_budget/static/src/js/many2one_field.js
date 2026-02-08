/** @odoo-module **/

import { Many2OneField } from "@web/views/fields/many2one/many2one_field";
import { patch } from "@web/core/utils/patch";

patch(Many2OneField.prototype, {
    get m2oProps() {
        const props = super.m2oProps;
        if (props.relation === "account.analytic.account") {
            props.context = {
                ...props.context,
                released_only: true,
            };
            props.canCreateEdit = false;
            props.canQuickCreate = false;
        }
        return props;
    },
});
