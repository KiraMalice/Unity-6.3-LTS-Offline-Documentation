---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.IPropertyDatabaseRecord-validRecord.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.IPropertyDatabaseRecord-validRecord.html"
source_sha256: 9bc11315a5ed25565abd0487d61426a040719ee8be11d73f99868836250a5325
---

# [IPropertyDatabaseRecord](Search.IPropertyDatabaseRecord.md).validRecord

## Declaration

```csharp
public bool validRecord;
```

### Description

Boolean indicating if the record is valid.

A record is invalid when it has been invalidated with [PropertyDatabase.Invalidate](Search.PropertyDatabase.Invalidate.md) and [PropertyDatabase.InvalidateMask](Search.PropertyDatabase.InvalidateMask.md).  
  
Additional resources: [PropertyDatabase.TryLoad](Search.PropertyDatabase.TryLoad.md)
