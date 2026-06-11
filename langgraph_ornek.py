# Çok basit bir LangGraph örneği — API anahtarı gerektirmez.
# Çalıştırmak için:  pip install langgraph  →  python langgraph_ornek.py

from typing import TypedDict
from langgraph.graph import StateGraph, START, END


# 1) Durum: grafın taşıdığı ortak veri
class State(TypedDict):
    sayi: int
    mesaj: str


# 2) Düğümler: durumu okur, değiştirdiği alanları döndürür
def iki_kati(state: State):
    return {"sayi": state["sayi"] * 2}


def kontrol(state: State):
    # Koşullu kenar için karar fonksiyonu: bir etiket döndürür
    return "buyuk" if state["sayi"] > 10 else "kucuk"


def buyuk_mesaj(state: State):
    return {"mesaj": f"{state['sayi']} büyük bir sayı!"}


def kucuk_mesaj(state: State):
    return {"mesaj": f"{state['sayi']} küçük bir sayı."}


# 3) Grafı kur
builder = StateGraph(State)
builder.add_node("iki_kati", iki_kati)
builder.add_node("buyuk", buyuk_mesaj)
builder.add_node("kucuk", kucuk_mesaj)

builder.add_edge(START, "iki_kati")
builder.add_conditional_edges("iki_kati", kontrol, {"buyuk": "buyuk", "kucuk": "kucuk"})
builder.add_edge("buyuk", END)
builder.add_edge("kucuk", END)

graph = builder.compile()


if __name__ == "__main__":
    print(graph.invoke({"sayi": 3, "mesaj": ""}))   # 3*2=6  → küçük
    print(graph.invoke({"sayi": 7, "mesaj": ""}))   # 7*2=14 → büyük
