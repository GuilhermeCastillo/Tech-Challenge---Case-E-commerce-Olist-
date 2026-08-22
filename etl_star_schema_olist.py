"""
ETL Olist - Star Schema
Tech Challenge FIAP/POSTECH - Fase 1
Objetivo: transformar as bases brutas do dataset Olist em um modelo
dimensional (star schema) pronto para consumo no Power BI / BI tools.

Estrutura gerada:
  Dimensões: dim_customer, dim_seller, dim_product, dim_date,
             dim_order_status, dim_payment_type, dim_order (atua também
             como dimensão de contexto do pedido, ligando às demais)
  Fatos:     fact_order_items, fact_payments, fact_reviews
"""

import pandas as pd
import numpy as np
import os

RAW_DIR = "archive"  # pasta com os CSVs brutos
OUT_DIR = "output"  # pasta de saida do modelo tratado
os.makedirs(OUT_DIR, exist_ok=True)


def categorizar_produto_generico(categoria):
    if pd.isna(categoria):
        return "nao_informado"
    if categoria in ["beleza_saude", "perfumaria", "fraldas_higiene"]:
        return "beleza_cuidado_pessoal"
    if categoria in [
        "cama_mesa_banho",
        "moveis_decoracao",
        "moveis_sala",
        "moveis_cozinha_area_de_servico_jantar_e_jardim",
        "moveis_escritorio",
        "moveis_quarto",
        "moveis_colchao_e_estofado",
        "casa_conforto",
        "casa_conforto_2",
        "utilidades_domesticas",
        "la_cuisine",
    ]:
        return "casa_mobiliario"
    if categoria in [
        "eletronicos",
        "informatica_acessorios",
        "pcs",
        "pc_gamer",
        "tablets_impressao_imagem",
        "audio",
        "consoles_games",
        "telefonia",
        "telefonia_fixa",
        "eletrodomesticos",
        "eletrodomesticos_2",
        "eletroportateis",
        "climatizacao",
        "portateis_casa_forno_e_cafe",
        "portateis_cozinha_e_preparadores_de_alimentos",
    ]:
        return "tecnologia"
    if categoria in ["brinquedos", "bebes", "fraldas_higiene"]:
        return "infantil"
    if categoria in [
        "livros_interesse_geral",
        "livros_tecnicos",
        "livros_importados",
        "cds_dvds_musicais",
        "dvds_blu_ray",
        "musica",
        "artes_e_artesanato",
        "artes",
    ]:
        return "midia_cultura"
    if categoria.startswith("construcao_ferramentas") or categoria in [
        "ferramentas_jardim",
        "sinalizacao_e_seguranca",
    ]:
        return "construcao_ferramentas"
    if categoria.startswith("fashion_") or categoria in [
        "malas_acessorios",
        "relogios_presentes",
    ]:
        return "moda_acessorios"
    if categoria in ["pet_shop", "flores"]:
        return "casa_pet_jardinagem"
    if categoria in ["alimentos", "alimentos_bebidas", "bebidas"]:
        return "alimentos_bebidas"
    if categoria in ["automotivo"]:
        return "automotivo"
    if categoria in [
        "agro_industria_e_comercio",
        "industria_comercio_e_negocios",
        "market_place",
        "seguros_e_servicos",
    ]:
        return "negocios_servicos"
    return "outros"


# ---------------------------------------------------------------
# 1. EXTRACT
# ---------------------------------------------------------------
def extract():
    files = {
        "orders": "olist_orders_dataset.csv",
        "order_items": "olist_order_items_dataset.csv",
        "products": "olist_products_dataset.csv",
        "payments": "olist_order_payments_dataset.csv",
        "reviews": "olist_order_reviews_dataset.csv",
        "sellers": "olist_sellers_dataset.csv",
        "customers": "olist_customers_dataset.csv",
        "cat_trans": "product_category_name_translation.csv",
    }
    return {k: pd.read_csv(os.path.join(RAW_DIR, f)) for k, f in files.items()}


# ---------------------------------------------------------------
# 2. TRANSFORM - Dimensões
# ---------------------------------------------------------------
def build_dim_customer(customers):
    dim = customers.drop_duplicates(subset=["customer_id"]).copy()
    dim = dim.rename(columns={"customer_zip_code_prefix": "customer_zip_code"})
    dim["customer_sk"] = np.arange(1, len(dim) + 1)
    return dim[
        [
            "customer_sk",
            "customer_id",
            "customer_unique_id",
            "customer_zip_code",
            "customer_city",
            "customer_state",
        ]
    ]


def build_dim_seller(sellers):
    dim = sellers.drop_duplicates(subset=["seller_id"]).copy()
    dim = dim.rename(columns={"seller_zip_code_prefix": "seller_zip_code"})
    dim["seller_sk"] = np.arange(1, len(dim) + 1)
    return dim[
        ["seller_sk", "seller_id", "seller_zip_code", "seller_city", "seller_state"]
    ]


def build_dim_product(products, cat_trans):
    dim = products.merge(cat_trans, on="product_category_name", how="left")
    dim["product_category_name"] = dim["product_category_name"].fillna("unknown")
    dim["product_category_name_english"] = dim["product_category_name_english"].fillna(
        "unknown"
    )
    dim = dim.drop_duplicates(subset=["product_id"]).copy()
    dim["product_sk"] = np.arange(1, len(dim) + 1)
    dim = dim.rename(
        columns={
            "product_category_name": "category_name_pt",
            "product_category_name_english": "category_name_en",
        }
    )
    return dim[
        [
            "product_sk",
            "product_id",
            "category_name_pt",
            "category_name_en",
            "product_weight_g",
            "product_length_cm",
            "product_height_cm",
            "product_width_cm",
            "product_photos_qty",
        ]
    ]


def build_dim_date(orders):
    date_cols = [
        "order_purchase_timestamp",
        "order_approved_at",
        "order_delivered_carrier_date",
        "order_delivered_customer_date",
        "order_estimated_delivery_date",
    ]

    all_dates = []

    for col in date_cols:
        if col in orders.columns:
            dates = pd.to_datetime(orders[col], errors="coerce").dropna().dt.normalize()
            all_dates.extend(dates.tolist())

    dim = pd.DataFrame({"date": sorted(pd.Series(all_dates).drop_duplicates())})
    dim["date_sk"] = dim["date"].dt.strftime("%Y%m%d").astype(int)
    dim["year"] = dim["date"].dt.year
    dim["quarter"] = dim["date"].dt.quarter
    dim["month"] = dim["date"].dt.month
    dim["month_name"] = dim["date"].dt.strftime("%b")
    dim["year_month"] = dim["date"].dt.strftime("%Y-%m")
    dim["day"] = dim["date"].dt.day
    dim["weekday"] = dim["date"].dt.day_name()

    return dim[
        [
            "date_sk",
            "date",
            "year",
            "quarter",
            "month",
            "month_name",
            "year_month",
            "day",
            "weekday",
        ]
    ]


def build_dim_order_status(orders):
    status = (
        orders[["order_status"]]
        .dropna()
        .drop_duplicates()
        .sort_values("order_status")
        .reset_index(drop=True)
    )

    status["order_status_sk"] = np.arange(1, len(status) + 1)

    return status[
        [
            "order_status_sk",
            "order_status",
        ]
    ]


def build_dim_payment_type(payments):
    dim = pd.DataFrame({"payment_type": payments["payment_type"].dropna().unique()})
    dim["payment_type_sk"] = np.arange(1, len(dim) + 1)
    return dim[["payment_type_sk", "payment_type"]]


def build_dim_order(orders, customers, dim_customer, dim_order_status, dim_date):
    date_cols = [
        "order_purchase_timestamp",
        "order_approved_at",
        "order_delivered_carrier_date",
        "order_delivered_customer_date",
        "order_estimated_delivery_date",
    ]

    df = orders.copy()

    for c in date_cols:
        df[c] = pd.to_datetime(df[c], errors="coerce")

    df = df.merge(
        dim_customer[["customer_id", "customer_sk"]], on="customer_id", how="left"
    )

    df = df.merge(
        dim_order_status[["order_status", "order_status_sk"]],
        on="order_status",
        how="left",
    )

    date_map = dim_date.set_index("date")["date_sk"]

    def to_sk(series):
        return series.dt.normalize().map(date_map).astype("Int64")

    df["purchase_date_sk"] = to_sk(df["order_purchase_timestamp"])
    df["delivered_customer_date_sk"] = to_sk(df["order_delivered_customer_date"])
    df["estimated_delivery_date_sk"] = to_sk(df["order_estimated_delivery_date"])

    df["delivery_time_days"] = (
        df["order_delivered_customer_date"] - df["order_purchase_timestamp"]
    ).dt.days

    df["is_late_delivery"] = (
        df["order_delivered_customer_date"] > df["order_estimated_delivery_date"]
    ).astype("Int64")

    df["order_sk"] = np.arange(1, len(df) + 1)

    return df[
        [
            "order_sk",
            "order_id",
            "customer_sk",
            "order_status_sk",
            "purchase_date_sk",
            "delivered_customer_date_sk",
            "estimated_delivery_date_sk",
            "delivery_time_days",
            "is_late_delivery",
        ]
    ]


# ---------------------------------------------------------------
# 3. TRANSFORM - Fatos
# ---------------------------------------------------------------
def build_fact_order_items(items, dim_order, dim_product, dim_seller):
    order_map = dim_order.set_index("order_id")["order_sk"]
    product_map = dim_product.set_index("product_id")["product_sk"]
    seller_map = dim_seller.set_index("seller_id")["seller_sk"]

    df = items.copy()
    df["order_sk"] = df["order_id"].map(order_map)
    df["product_sk"] = df["product_id"].map(product_map)
    df["seller_sk"] = df["seller_id"].map(seller_map)
    df["total_item_value"] = df["price"] + df["freight_value"]
    df["order_item_sk"] = np.arange(1, len(df) + 1)
    return df[
        [
            "order_item_sk",
            "order_sk",
            "order_item_id",
            "product_sk",
            "seller_sk",
            "price",
            "freight_value",
            "total_item_value",
        ]
    ]


def build_fact_payments(payments, dim_order, dim_payment_type):
    order_map = dim_order.set_index("order_id")["order_sk"]
    ptype_map = dim_payment_type.set_index("payment_type")["payment_type_sk"]

    df = payments.copy()
    df["order_sk"] = df["order_id"].map(order_map)
    df["payment_type_sk"] = df["payment_type"].map(ptype_map)
    df["payment_sk"] = np.arange(1, len(df) + 1)
    return df[
        [
            "payment_sk",
            "order_sk",
            "payment_sequential",
            "payment_type_sk",
            "payment_installments",
            "payment_value",
        ]
    ]


def build_fact_reviews(reviews, dim_order):
    order_map = dim_order.set_index("order_id")["order_sk"]
    df = reviews.copy()
    df["order_sk"] = df["order_id"].map(order_map)
    for c in ["review_creation_date", "review_answer_timestamp"]:
        df[c] = pd.to_datetime(df[c], errors="coerce")
    df["review_sk"] = np.arange(1, len(df) + 1)
    return df[
        [
            "review_sk",
            "order_sk",
            "review_id",
            "review_score",
            "review_comment_title",
            "review_comment_message",
            "review_creation_date",
            "review_answer_timestamp",
        ]
    ]


# ---------------------------------------------------------------
# 4. LOAD
# ---------------------------------------------------------------
def load(tables: dict):
    for name, df in tables.items():
        path = os.path.join(OUT_DIR, f"{name}.csv")
        df.to_csv(path, index=False)
        print(f"[OK] {name}: {df.shape[0]} linhas, {df.shape[1]} colunas -> {path}")


# ---------------------------------------------------------------
# MAIN
# ---------------------------------------------------------------
def run_etl():
    raw = extract()

    dim_customer = build_dim_customer(raw["customers"])
    dim_seller = build_dim_seller(raw["sellers"])
    dim_product = build_dim_product(raw["products"], raw["cat_trans"])
    dim_product["macro_categoria"] = dim_product["category_name_pt"].apply(
        categorizar_produto_generico
    )
    dim_date = build_dim_date(raw["orders"])
    dim_order_status = build_dim_order_status(raw["orders"])
    dim_payment_type = build_dim_payment_type(raw["payments"])
    dim_order = build_dim_order(
        raw["orders"], raw["customers"], dim_customer, dim_order_status, dim_date
    )

    fact_order_items = build_fact_order_items(
        raw["order_items"], dim_order, dim_product, dim_seller
    )
    fact_payments = build_fact_payments(raw["payments"], dim_order, dim_payment_type)
    fact_reviews = build_fact_reviews(raw["reviews"], dim_order)

    load(
        {
            "dim_customer": dim_customer,
            "dim_seller": dim_seller,
            "dim_product": dim_product,
            "dim_date": dim_date,
            "dim_order_status": dim_order_status,
            "dim_payment_type": dim_payment_type,
            "dim_order": dim_order,
            "fact_order_items": fact_order_items,
            "fact_payments": fact_payments,
            "fact_reviews": fact_reviews,
        }
    )


if __name__ == "__main__":
    run_etl()
