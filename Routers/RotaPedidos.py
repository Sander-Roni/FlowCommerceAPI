from fastapi import APIRouter, Depends, HTTPException
from Models.EcommerceModel import Pedidos
from Schemas.EcommerceSchema import SchemaPedidos
from dependencies import EcommerceSession

PedidoApp = APIRouter(prefix="/Pedidos", tags=["Sessão Pedidos"])

@PedidoApp.post("/")
async def CadastrarPedido(PedidoSchema : SchemaPedidos, SessionPedidos = Depends(EcommerceSession)):
    ''' Pedido dos Clientes'''
    pedidos = SessionPedidos.query(Pedidos).filter(Pedidos.cliente_id == PedidoSchema.cliente_id).first()
    if pedidos:
        raise HTTPException(status_code = 400, detail = "O Serial desse cliente já foi feito...")
    novo_pedido = Pedidos(
        cliente_id = PedidoSchema.cliente_id,
        Produto_id = PedidoSchema.Produto_id,
        TipoPedido = PedidoSchema.TipoPedido,
        priorizacao  = PedidoSchema.priorizacao,
        DataSaida = PedidoSchema.DataSaida,
        DataChegada = PedidoSchema.DataChegada,
        Matriz = PedidoSchema.Matriz,
        Fabricacao = PedidoSchema.Fabricacao,
        quantidade = PedidoSchema.quantidade,
        Status = PedidoSchema.Status
    )

    SessionPedidos.add(novo_pedido)
    SessionPedidos.commit()

    return {"Mensagem":"Pedido realizado com sucesso."}



@PedidoApp.get("/")
async def ConsultarPedido(SessionPedidos = Depends(EcommerceSession)):
     return SessionPedidos.query(Pedidos).all()

@PedidoApp.put("/")
async def AtualizarPedido(Pedidos_id : int, PedidoSchema : SchemaPedidos, SessionPedidos = Depends(EcommerceSession)):
    pedidos = SessionPedidos.query(Pedidos).filter(Pedidos.id == Pedidos_id).first()

    if not pedidos:
        raise HTTPException(status_code=400, detail="O Pedido não pode ser Atualizado, pois já Existe")
    
    pedidos.cliente_id = PedidoSchema.cliente_id
    pedidos.Produto_id = PedidoSchema.Produto_id
    pedidos.TipoPedido = PedidoSchema.TipoPedido
    pedidos.priorizacao  = PedidoSchema.priorizacao
    pedidos.DataSaida = PedidoSchema.DataSaida
    pedidos.DataChegada = PedidoSchema.DataChegada
    pedidos.Matriz = PedidoSchema.Matriz
    pedidos.Fabricacao = PedidoSchema.Fabricacao
    pedidos.quantidade = PedidoSchema.quantidade
    pedidos.Status = PedidoSchema.Status

    SessionPedidos.commit()

    return {"Mensagem":"Pedidos Alterados com Sucesso!"}

@PedidoApp.delete("/")
async def DeletarPedido(Pedidos_id : int, SessionPedidos = Depends(EcommerceSession)):
    pedidos = SessionPedidos.query(Pedidos).filter(Pedidos.id == Pedidos_id).first()

    if not pedidos:
        raise HTTPException(status_code=400, detail="O Pedido não pode ser Encontrado.")
    
    SessionPedidos.delete(pedidos)
    SessionPedidos.commit()

    return {"Mensagem":"Pedido Excluido com Sucesso!"}
