from fastapi import FastAPI
from Models.EcommerceModel import base,db

base.metadata.create_all(bind=db)

app = FastAPI()

from Routers.RotaClientes import ClientApp
from Routers.RotaPedidos import PedidoApp
from Routers.RotaProdutos import ProductAPP

app.include_router(ClientApp)
app.include_router(PedidoApp)
app.include_router(ProductAPP)