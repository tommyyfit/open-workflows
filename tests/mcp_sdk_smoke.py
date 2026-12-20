"""Explicit optional integration test: connect to the actual local MCP process."""
import asyncio
import sys
from mcp import ClientSession,StdioServerParameters
from mcp.client.stdio import stdio_client
async def smoke():
 async with stdio_client(StdioServerParameters(command=sys.executable,args=["-B","-m","openworkflows.mcp_server"])) as (r,w):
  async with ClientSession(r,w) as c:
   init=await c.initialize()
   assert init.serverInfo.name=="OpenWorkflows Offline"
   ts=(await c.list_tools()).tools
   assert {t.name for t in ts}=={"reconcile_transactions","model_dcf","summarize_table"}
   assert all(t.annotations.readOnlyHint and t.annotations.openWorldHint is False for t in ts)
   both={'date':'2026-03-01','currency':'CZK','amountMinor':42,'reference':'T'}
   cases=[
     ("reconcile_transactions",dict(period={"start":"2026-03-01","end":"2026-03-02"},dateToleranceDays=1,ledger=[dict(id="L1",**both)],bank=[dict(id="B1",**both)]),"matches",[{"ledger":"L1","bank":"B1","rule":"unique_reference"}]),
     ("model_dcf",dict(model=dict(currency="CZK",unit="millions",valuationDate="2025-12-31",wacc=.1,growth=0,terminalNormalized=True),forecasts=[dict(year=2026,ebit=8,da=3,capex=2,nwcChange=1,cashTaxes=0)],scenarios=[]),"fcff",[8.0]),
     ("summarize_table",dict(columns=["units"],rows=[[0],[None],[2],[2]]),"duplicate_rows",1)]
   for name,args,field,want in cases:
    res=await c.call_tool(name,args)
    assert not res.isError and res.structuredContent[field]==want,(name,res)
   for name,args in [("summarize_table",{"columns":["x"],"rows":[[1,2]]}),("model_dcf",{}),("reconcile_transactions",dict(cases[0][1],dateToleranceDays=-1))]:
    assert (await c.call_tool(name,args)).isError,name
   for fields in ({"taxRate": .5}, {}):
    args = cases[1][1]
    model = dict(args["model"])
    fc = dict(args["forecasts"][0])
    if fields:
     fc.update(fields)
    else:
     model["cash"] = -10
    assert (await c.call_tool("model_dcf", dict(args, forecasts=[fc], model=model))).isError
   assert not any(t.name in {"list_files", "exec", "send", "write_file", "open_url"} for t in ts)
   print("PASS protocol",init.protocolVersion,"tools=3 valid=3 invalid=5")
if __name__=="__main__":
 asyncio.run(smoke())
