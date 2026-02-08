/** @odoo-module **/

import { AnalyticDistribution } from "@analytic/components/analytic_distribution/analytic_distribution";
import { patch } from "@web/core/utils/patch";

patch(AnalyticDistribution.prototype, {
    recordProps(line) {
        const res = super.recordProps(line);
        if (res?.fields) {
            for (const fieldName in res.fields) {
                const field = res.fields[fieldName];
                if (field?.domain) {
                    field.domain.push(
                        ["cost_allocation", "in", ["0", false]]
                    );
                }
            }
        }
        return res;
    },
});
