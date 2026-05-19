from pydantic import BaseModel, field_validator
from typing import Optional
from datetime import date
import re

class SchemaClients(BaseModel):
    nome : str 
    sobrenome: str
    idade : int
    telefone : str
    residencia : str 
    status : str 
    cep : str 
    
    @field_validator("telefone")
    @classmethod

    def ValidarTelefone(cls, value):
        regex = r"^(\d{2})\s(\d{4,5})-\d{4,5}$"
        if not re.match(regex, str(value)):
            raise ValueError("Telefone invalido")
        
        return value
    
    class Config:
        from_attributes = True 

class SchemaProducts(BaseModel):
    NomeProduto : str 
    serialProduto : str
    observacoes : str
    classificacao : int
    @field_validator("serialProduto")
    @classmethod

    def ValidarSerial(cls, value):
        regex = r"^(?=.*[A-Z])(?=.*[a-z])(?=.*\d)(?=.*[@_#$!])[A-Za-z\d@_#$!]{1,12}$"

        if not re.match(regex, str(value)):
            raise ValueError("Serial Invalido")
        return value
    
    class Config:
        from_attributes = True 


class SchemaPedidos(BaseModel):
    cliente_id : str
    Produto_id : str 
    TipoPedido : str 
    priorizacao : str
    DataSaida : Optional[date]
    DataChegada : Optional[date]
    Matriz : str 
    Fabricacao : Optional[date]
    quantidade : int
    Status : str


    @field_validator("cliente_id","Produto_id")
    @classmethod

    def ValidarIds(cls, value):
        regex = r"^(?!.*\s)(?=.*000)\d{18}$"

        if not re.match(regex, str(value)):
            raise ValueError("id  Invalido")
        return value    



    class Config:
        from_attributes = True 

