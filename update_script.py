import frappe
script_text = """
frappe.ui.form.on('MH_Chatbot_Consultation_Glific', {
    refresh: function(frm) {
        if (frappe.user.has_role('System Manager')) return;

        if (frappe.user.has_role('Data Entry Operator')) {
            const tabs = [
                'phq_tab', 'gad2_tab', 'padis_tab', 
                'ai_output_tab', 'similarity_scorecalculated_tab', 
                'similarity_scorehuman_tab'
            ];

            tabs.forEach(function(t) {
                // 1. Standard hide
                frm.set_df_property(t, 'hidden', 1);
                
                // 2. CSS hide (The fail-safe)
                document.querySelectorAll('[data-fieldname="' + t + '"]').forEach(el => {
                    if (el) el.style.display = 'none';
                });
            });
        }
    }
});
"""
frappe.db.set_value('Client Script', 'MH_Chatbot_Master_Script', 'script', script_text)
frappe.db.commit()
print("Success")
