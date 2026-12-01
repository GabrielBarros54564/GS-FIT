-- Pode ser aplicado em um banco ja configurado, sem apagar registros.
BEGIN;
CREATE INDEX IF NOT EXISTS idx_treino_conta_aluno ON public.treino (codigo_usuario, codigo_aluno);
CREATE INDEX IF NOT EXISTS idx_treino_conta_instrutor ON public.treino (codigo_usuario, codigo_instrutor);
CREATE INDEX IF NOT EXISTS idx_aluno_conta_nome ON public.aluno (codigo_usuario, nome);
CREATE INDEX IF NOT EXISTS idx_instrutor_conta_nome ON public.instrutor (codigo_usuario, nome);
COMMIT;
