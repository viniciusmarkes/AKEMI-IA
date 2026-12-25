# -*- coding: utf-8 -*-
"""Política de autonomia da AKEMI; não concede privilégios do Windows por si só."""
from dataclasses import dataclass
from enum import Enum

class NivelOperacao(str, Enum):
    LEITURA = "leitura"
    ROTINA = "rotina"
    INSTALACAO = "instalacao"
    SISTEMA = "sistema"
    DESTRUTIVA = "destrutiva"
    EXTERNA = "externa"

@dataclass(frozen=True)
class PoliticaAutonomia:
    executar_tarefas_rotineiras: bool = True
    criar_codigo_e_modulos: bool = True
    editar_modulos_em_area_de_trabalho: bool = True
    pesquisar_documentacao: bool = True
    testar_em_sandbox: bool = True
    organizar_arquivos_autorizados: bool = True
    abrir_programas_e_automatizar_interface: bool = True
    instalar_dependencias_em_ambiente_virtual: bool = True
    exigir_aprovacao_instalacao_global: bool = True
    exigir_aprovacao_alteracao_windows: bool = True
    exigir_aprovacao_exclusao_ou_sobrescrita: bool = True
    exigir_aprovacao_publicacao_ou_envio_externo: bool = True
    exigir_aprovacao_credenciais_e_contas: bool = True
    exigir_aprovacao_acoes_financeiras: bool = True
    manter_log_de_acoes: bool = True
    backup_antes_de_editar: bool = True
    testar_antes_de_ativar_atualizacao: bool = True
    manter_versao_anterior: bool = True
    permitir_rollback: bool = True

POLITICA = PoliticaAutonomia()

def pode_executar_sem_confirmacao(nivel: NivelOperacao) -> bool:
    if nivel in (NivelOperacao.LEITURA, NivelOperacao.ROTINA):
        return True
    if nivel == NivelOperacao.INSTALACAO:
        return POLITICA.instalar_dependencias_em_ambiente_virtual
    return False

def resumo_autonomia() -> dict:
    return {
        "identidade": "AKEMI",
        "modo": "autonomia_ampla_com_aprovacao_de_alto_impacto",
        "tarefas_rotineiras_sem_confirmacao": POLITICA.executar_tarefas_rotineiras,
        "criar_e_editar_codigo_em_area_de_trabalho": POLITICA.criar_codigo_e_modulos,
        "testes_isolados": POLITICA.testar_em_sandbox,
        "instalar_dependencias_em_venv": POLITICA.instalar_dependencias_em_ambiente_virtual,
        "aprovacao_necessaria": [
            "instalacao global ou privilegios administrativos",
            "alteracoes criticas no Windows ou desativar protecoes",
            "excluir ou sobrescrever dados",
            "publicar ou enviar dados para fora",
            "alterar credenciais, contas ou realizar transacoes financeiras",
        ],
        "governanca": {
            "registrar_acoes": POLITICA.manter_log_de_acoes,
            "backup_antes_de_editar": POLITICA.backup_antes_de_editar,
            "testar_antes_de_ativar": POLITICA.testar_antes_de_ativar_atualizacao,
            "manter_versao_anterior": POLITICA.manter_versao_anterior,
            "rollback": POLITICA.permitir_rollback,
        },
    }
