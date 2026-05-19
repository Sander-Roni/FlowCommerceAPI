from sqlalchemy import create_engine,String , Integer, Column, Date, ForeignKey
from sqlalchemy.orm import declarative_base

db = create_engine("sqlite:///Ecommerce_Simples.db")

base = declarative_base()

class Clientes(base):
    __tablename__ = "Clientes"

    ''' Tabela de Clientes '''

    id = Column("id",Integer,primary_key=True,autoincrement=True)
    nome = Column("nome",String)
    sobrenome = Column("sobrenome",String)
    idade = Column("idade",Integer)
    telefone = Column("telefone",String)
    residencia = Column("residencia",String) 
    status = Column("status",String) 
    cep = Column("cep",String)

class Produtos(base):
    __tablename__ = "Produtos"

    ''' Tabela de Produtos'''
    id = Column("id",Integer,primary_key=True,autoincrement=True)
    NomeProduto = Column("nome_produto",String)
    serialProduto = Column("serial_produto",String)
    observacoes = Column("observacoes",String)
    classificacao = Column("classificacao",Integer)

class Pedidos(base):
    __tablename__ = "Pedidos"

    ''' Tabela de Pedidos'''
    id = Column("id",Integer,primary_key=True,autoincrement=True)
    cliente_id = Column("cliente_id",Integer, ForeignKey("Clientes.id"))
    Produto_id = Column("Produto_id",Integer, ForeignKey("Produtos.id")) 
    TipoPedido = Column("TipoPedido",String)
    priorizacao = Column("priorizacao",String)
    DataSaida = Column("Data_Saida",Date)
    DataChegada = Column("Data_Chegada",Date)
    Matriz = Column("Matriz",String) 
    Fabricacao = Column("Fabricacao",Date)
    quantidade = Column("quantidade",Integer)
    Status = Column("Status",String)