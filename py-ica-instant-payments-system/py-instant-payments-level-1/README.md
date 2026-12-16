# 🎯 SIMULADO 5 — Sistema de Pix
### 2 Níveis · Validações · Corner Cases 💸

---

## 📖 O Cenário

Um mini sistema de Pix. Contas têm saldo, podem registrar chaves Pix e enviar dinheiro **usando a chave** do destinatário. O sistema guarda cada transferência pra gerar extrato e relatórios.

Tema parecido com o que cai em teste de fintech, mas só usa o que você já praticou: dicionários, listas, filtros, agregação e ordenação com desempate.

---

## 🟢 Nível 1 — Contas, Chaves e Envio

### `create_account(account_id: str, name: str, initial_balance: int) -> bool`
- Cria uma conta
- **Validações:**
  - `account_id` vazio ou None → False
  - `name` vazio ou None → False
  - `initial_balance` < 0 → False (saldo **0 é válido**)
  - Conta já existe → False

### `register_key(account_id: str, key: str) -> bool`
- Registra uma chave Pix para a conta
- **Validações:**
  - Conta não existe → False
  - `key` vazia ou None → False
  - A chave já está registrada (**em qualquer conta**) → False
  - Cada conta pode ter no **máximo 3 chaves** → a 4ª retorna False

### `send_pix(from_id: str, key: str, amount: int, timestamp: int) -> bool`
- Envia `amount` da conta `from_id` para o dono da chave `key`
- **Validações:**
  - Conta de origem não existe → False
  - Chave não existe → False
  - `amount` <= 0 → False
  - `timestamp` < 0 → False
  - Dono da chave é a **própria conta** de origem → False
  - Saldo insuficiente → False (saldo **igual** ao valor é permitido, ficando com 0)
- **Se válido:** debita da origem, credita no destino e **guarda a transferência** (origem, destino, valor, timestamp)

### `get_balance(account_id: str) -> int | None`
- Retorna o saldo
- Conta não existe → None

---

## 🟡 Nível 2 — Extrato e Relatórios

### `get_statement(account_id: str) -> list[dict] | None`
- Retorna todas as transferências **enviadas e recebidas** pela conta
```python
[
    {"type": "received", "counterpart": "bia", "amount": 50, "timestamp": 200},
    {"type": "sent", "counterpart": "caio", "amount": 30, "timestamp": 100}
]
```
- `counterpart` é o `account_id` da **outra ponta** da transferência
- **Ordenado:** `timestamp` decrescente (mais recente primeiro), desempate por `counterpart` em ordem alfabética
- **Validações:**
  - Conta não existe → None
  - Conta sem transferências → []

### `top_recipient(account_id: str) -> str | None`
- Retorna o `account_id` que **mais recebeu dinheiro** (soma dos valores) enviado por essa conta
- **Desempate:** ordem alfabética do `account_id`
- **Validações:**
  - Conta não existe → None
  - Conta nunca enviou nada → None

### `top_balances(n: int) -> list[tuple[str, int]]`
- Retorna as `n` contas com maior saldo, no formato `(account_id, saldo)`
- **Ordenado:** saldo decrescente, desempate por `account_id` alfabético
- **Validações:**
  - `n` <= 0 → []
  - `n` maior que o total de contas → retorna todas
  - Nenhuma conta → []

---

## 🧪 Exemplos de Corner Cases

```python
p = PixSystem()

# CORNER CASE 1: Saldo inicial zero é válido
p.create_account("ana", "Ana", 0)            # True
p.create_account("bia", "Bia", -1)           # False

# CORNER CASE 2: Chave duplicada entre contas diferentes
p.create_account("bia", "Bia", 100)
p.register_key("ana", "ana@email.com")       # True
p.register_key("bia", "ana@email.com")       # False (já é da Ana)

# CORNER CASE 3: Limite de 3 chaves
p.register_key("ana", "k1")                  # True
p.register_key("ana", "k2")                  # True (3ª chave da Ana)
p.register_key("ana", "k3")                  # False (4ª)

# CORNER CASE 4: Enviar pra si mesmo
p.send_pix("ana", "ana@email.com", 10, 1)    # False

# CORNER CASE 5: Saldo exato
p.send_pix("bia", "ana@email.com", 100, 2)   # True (Bia fica com 0)
p.send_pix("bia", "ana@email.com", 1, 3)     # False (saldo 0)

# CORNER CASE 6: Valor inválido
p.send_pix("ana", "k1", 0, 4)                # False

# CORNER CASE 7: Empate no top_balances
# ana: 100 e bia: 100 → [("ana", 100), ("bia", 100)]

# CORNER CASE 8: Extrato vazio
p.get_statement("conta_nova")                # [] (existe, sem transferências)
p.get_statement("fantasma")                  # None (não existe)
```

---

## 📝 Estrutura de Dados Sugerida

```python
def __init__(self):
    self.accounts = {
        "ana": {"name": "Ana", "balance": 100}
    }
    self.keys = {
        "ana@email.com": "ana"      # chave → dono
    }
    self.transfers = [
        {"from": "bia", "to": "ana", "amount": 50, "timestamp": 200}
    ]
```

Antes de codificar, pense:
- Por que `keys` é um dicionário `chave → dono`? Qual operação isso deixa fácil?
- Como contar quantas chaves uma conta já tem?
- No extrato, a mesma transferência aparece como `sent` pra um lado e `received` pro outro. Como você monta isso a partir de **uma** lista de transferências?

---

## 💪 Desafio

**60 minutos. Implemente os 2 níveis.**

Faça o template mental antes de cada função:
1. Qual é o padrão?
2. Desenhe os dados
3. Valide a entrada (e a ordem das validações: entrada primeiro, depois existência, depois regra de negócio)

**Bora! 🚀**
