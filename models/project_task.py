# -*- coding: utf-8 -*-
from odoo import api, fields, models


class ProjectTask(models.Model):
    _inherit = 'project.task'

    # Campo related al progetto, store=True per poter filtrare/raggruppare
    is_dev_project = fields.Boolean(
        related='project_id.is_dev_project',
        store=True,
        readonly=True,
        string='Is Dev Project',
    )

    is_epic = fields.Boolean(string='Is Epic')

    epic_id = fields.Many2one(
        comodel_name='project.task',
        string='Epic',
        domain="[('is_epic', '=', True), ('project_id', '=', project_id)]",
        help="Epic di appartenenza del task. Selezionabile solo tra i task del "
             "medesimo progetto con flag 'Is Epic' attivo.",
    )

    release = fields.Integer(string='Release')
    sprint = fields.Integer(string='Sprint')
    us_code = fields.Char(string='US Code')
    estimate = fields.Integer(string='Estimate')

    value = fields.Selection(
        selection=[
            ('0', '0'),
            ('25', '25'),
            ('50', '50'),
            ('75', '75'),
            ('100', '100'),
        ],
        string='Value',
    )

    application_ids = fields.Many2many(
        comodel_name='project.application',
        relation='project_task_application_rel',
        column1='task_id',
        column2='application_id',
        string='Application',
    )

    acceptance_criteria = fields.Html(string='Acceptance Criteria', sanitize=False)
    dev_notes = fields.Html(string='Note', sanitize=False)

    @api.onchange('is_epic')
    def _onchange_is_epic(self):
        # Se il task diventa Epic, azzero il legame all'epic padre
        for rec in self:
            if rec.is_epic:
                rec.epic_id = False

    @api.onchange('project_id')
    def _onchange_project_id_clear_epic(self):
        # Se cambia il progetto, l'epic_id collegato potrebbe non essere
        # piu' coerente: lo azzeriamo per sicurezza
        for rec in self:
            if rec.epic_id and rec.epic_id.project_id != rec.project_id:
                rec.epic_id = False
