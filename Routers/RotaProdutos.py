from Models.EcommerceModel import Produtos
from Schemas.EcommerceSchema import SchemaProducts
from dependencies import EcommerceSession
from fastapi import APIRouter,Depends,HTTPException

ProductAPP = APIRouter(prefix="/Produtos",tags=["Produtos"])

@ProductAPP.post("/")
async def Cadastrar_Produto(ProductSchema : SchemaProducts, Produtos_ = Depends(EcommerceSession)):
    produtos = Produtos_.query(Produtos).filter(Produtos.serialProduto == ProductSchema.serialProduto).first()
    if produtos:
        raise HTTPException(status_code = 400, detail = "Já existe um Produto com esse id")

    novo_produto = Produtos(
        NomeProduto = ProductSchema.NomeProduto,
        serialProduto = ProductSchema.serialProduto,
        observacoes = ProductSchema.observacoes,
        classificacao = ProductSchema.classificacao
    )

    Produtos_.add(novo_produto)
    Produtos_.commit()

    return {"Mensagem":"Produtos Criados com Sucesso!"}
        


@ProductAPP.get("/")
async def Consultar_Produto(Produtos_ = Depends(EcommerceSession)):
    return Produtos_.query(Produtos).all



@ProductAPP.put("/")
async def Alterar_Produto(produtos_id: int, ProductSchema: SchemaProducts, Produtos_ = Depends(EcommerceSession)):
    produtos = Produtos_.query(Produtos).filter(Produtos.id == produtos_id).first()
    if not produtos:
        raise HTTPException(status_code=400, detail="O Produto não Atualizou")

    produtos.NomeProduto = ProductSchema.NomeProduto
    produtos.serialProduto = ProductSchema.serialProduto
    produtos.observacoes = ProductSchema.observacoes
    produtos.classificacao = ProductSchema.classificacao

    Produtos_.commit()

    return {"Mensagem":"Produtos Alterados com Sucesso!"}


@ProductAPP.delete("/")
async def Deletar_Produto(produtos_id : int, Produtos_ = Depends(EcommerceSession)):
    produtos = Produtos_.query(Produtos).filter(Produtos.id == produtos_id).first()
    if not produtos:
        raise HTTPException(status_code=400, detail="O Produto não foi excluido")
    Produtos_.delete(produtos)
    Produtos_.commit()

    return {"Mensagem":"Produtos Excluidos com Sucesso!"}
