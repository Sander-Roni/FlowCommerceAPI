from fastapi import APIRouter, Depends, HTTPException
from Models.EcommerceModel import Clientes
from Schemas.EcommerceSchema import SchemaClients
from dependencies import EcommerceSession

ClientApp = APIRouter(prefix="/Clientes",tags=["cadastro"])

###################################################################################################

@ClientApp.post("/")
async def Cadastrar(ClientSchema : SchemaClients, SessionCli = Depends(EcommerceSession)):
    ''' Cadastro do Cliente'''
    clientes = SessionCli.query(Clientes).filter(Clientes.nome == ClientSchema.nome).first()

    if clientes:
        raise HTTPException(status_code=400, detail="este nome já existe...")
    
    novo_cliente = Clientes(
        nome = ClientSchema.nome,
        sobrenome = ClientSchema.sobrenome,
        idade = ClientSchema.idade,
        telefone = ClientSchema.telefone,
        residencia =  ClientSchema.residencia,
        status = ClientSchema.status,
        cep = ClientSchema.cep
    )

    SessionCli.add(novo_cliente)
    SessionCli.commit()

    return {"Mensagem":"Cliente Cadastrado com sucesso."}

###################################################################################################

@ClientApp.get("/")
async def Consulta(SessionCli = Depends(EcommerceSession)):
    '''Consulta de Usuario'''
    return SessionCli.query(Clientes).all()

###################################################################################################

@ClientApp.delete("/")
async def Excluir(cliente_id : int, SessionCli = Depends(EcommerceSession)):
    ''' Exclusão de Usuário'''
    clientes = SessionCli.query(Clientes).filter(Clientes.id == cliente_id).first()

    if not clientes:
        raise HTTPException(status_code=400, detail="Cliente não foi encontrado.")
    SessionCli.delete(clientes)
    SessionCli.commit()

    return {"Mensagem":"Cliente Excluido com sucesso."}

###################################################################################################

@ClientApp.put("/{cliente_id}")
async def AtualizarClientes(cliente_id : int, SchemaClients : SchemaClients, SessionCli = Depends(EcommerceSession)):
    ''' Atualização do Cliente'''
    clientes = SessionCli.query(Clientes).filter(Clientes.id == cliente_id).first()

    if not clientes:
        raise HTTPException(status_code=400, detail="O Nome não foi encontrado...")
    
    clientes.nome = SchemaClients.nome
    clientes.sobrenome = SchemaClients.sobrenome
    clientes.idade = SchemaClients.idade
    clientes.telefone = SchemaClients.telefone
    clientes.residencia =  SchemaClients.residencia
    clientes.status = SchemaClients.status
    clientes.cep = SchemaClients.cep

    SessionCli.commit()

    return {"Mensagem":"Cliente Atualizado com sucesso."}

