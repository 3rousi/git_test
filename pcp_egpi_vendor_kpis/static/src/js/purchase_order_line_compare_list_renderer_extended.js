/** @odoo-module */

import { PurchaseOrderLineCompareListRenderer } from '@purchase_requisition/views/list/purchase_order_line_compare_list_renderer'; // <-- Change this to the actual path
import { onWillStart, useState, useSubEnv } from "@odoo/owl";

export class PurchaseOrderLineCompareListRendererExtended extends PurchaseOrderLineCompareListRenderer {
    setup() {
        super.setup();
        // Add best_kpi_ids to state
        this.bestFields.best_kpi_ids = [];

        // Extend the onWillStart
        onWillStart(async () => {
            await this.updateBestFields();
        });

        // Extend the environment button behavior
        const defaultOnClickViewButton = this.env.onClickViewButton;
        useSubEnv({
            onClickViewButton: async (params) => {
                await defaultOnClickViewButton(params);
                await this.updateBestFields();
            }
        });
    }

    async updateBestFields() {
        const result = await this.props.list.model.orm.call(
            "purchase.order",
            "get_tender_best_lines",
            [this.props.list.context.purchase_order_id || this.props.list.context.active_id],
            { context: this.props.list.context }
        );

        // Unpack all four return values
        [
            this.bestFields.best_price_ids,
            this.bestFields.best_date_ids,
            this.bestFields.best_price_unit_ids,
            this.bestFields.best_kpi_ids, // ✅ New field
        ] = result;
    }

    getCellClass(column, record) {
        let classNames = super.getCellClass(...arguments);
        const { resId } = record;
        const isBestKpi = this.bestFields.best_kpi_ids.includes(resId);

        if (
            (column.name === "vendor_kpi" && isBestKpi) ||  // ✅ New logic
            (column.name === "price_subtotal" && this.bestFields.best_price_ids.includes(resId)) ||
            (column.name === "price_total_cc" && this.bestFields.best_price_ids.includes(resId)) ||
            (column.name === "date_planned" && this.bestFields.best_date_ids.includes(resId)) ||
            (column.name === "price_unit" && this.bestFields.best_price_unit_ids.includes(resId))
        ) {
            classNames += " text-success";
        }
        return classNames;
    }
}
