/** @odoo-module **/

import { registry } from "@web/core/registry";
import { PurchaseOrderLineCompareListRendererExtended } from "./purchase_order_line_compare_list_renderer_extended";

// Get existing view definition
const existingView = registry.category("views").get("purchase_order_line_compare");

if (existingView) {
    // Replace the Renderer with your extended one
    existingView.Renderer = PurchaseOrderLineCompareListRendererExtended;
}

