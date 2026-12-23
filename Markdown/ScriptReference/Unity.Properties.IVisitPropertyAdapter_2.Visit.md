---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Properties.IVisitPropertyAdapter_2.Visit.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Properties.IVisitPropertyAdapter_2.Visit.html"
source_sha256: 8fa6495ad38e21fdc3ad452a9fb574eee74882b9cb9c18f9defdf6b1525db6ed
---

# [IVisitPropertyAdapter<T0,T1>](Unity.Properties.IVisitPropertyAdapter_2.md).Visit

## Declaration

```csharp
public void Visit(VisitContext<TContainer,TValue> context,
ref TContainer container,
ref TValue value);
```

### Parameters

| Parameter | Description |
| --- | --- |
| context | The context being visited. |
| container | The container being visited. |
| value | The value being visited. |

### Description

Invoked when the visitor encounters specific a `TContainer` and `TValue` pair.
