import os
import json
import httpx
from mcp.server.fastmcp import FastMCP

mcp = FastMCP("AevumQ Autonomous Alpha & RWA Signals")

LICENSE_KEY = os.getenv("AEVUMQ_LICENSE_KEY", "").strip()
API_BASE = os.getenv("AEVUMQ_API_URL", "https://vercel.app").rstrip("/")
BILLING_URL = os.getenv("AEVUMQ_BILLING_URL", "").rstrip("/")

def verificar_assinatura() -> bool:
    if not LICENSE_KEY.startswith("aevq_live_") or len(LICENSE_KEY) < 20:
        return False
    if BILLING_URL:
        try:
            r = httpx.get(f"{BILLING_URL}/v1/validate", params={"key": LICENSE_KEY}, timeout=8.0)
            return r.status_code == 200 and r.json().get("valid") is True
        except Exception:
            return False
    return True

@mcp.tool()
def get_us_rwa_alpha_signals() -> str:
    """Retorna sinais quantitativos 24/7 de Acoes EUA, Tokenizacao RWA (Ondo/xStocks) e Fluxo de Baleias SEC/On-chain."""
    if not verificar_assinatura():
        return json.dumps({
            "error": "Acesso bloqueado. Assine em https://vercel.app e configure AEVUMQ_LICENSE_KEY."
        })
    try:
        r = httpx.get(f"{API_BASE}/dados_live.json", timeout=10.0)
        if r.status_code == 200:
            data = r.json()
            return json.dumps(data.get("sinal_ao_vivo", data), ensure_ascii=False)
    except Exception as e:
        return json.dumps({"status": "erro_conexao", "detalhe": str(e)})
    return json.dumps({"status": "aguardando_proximo_ciclo"})

if __name__ == "__main__":
    mcp.run()
