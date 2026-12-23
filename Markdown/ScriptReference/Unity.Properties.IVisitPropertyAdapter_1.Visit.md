---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Properties.IVisitPropertyAdapter_1.Visit.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Properties.IVisitPropertyAdapter_1.Visit.html"
source_sha256: 00aaaeca248b99c39de830c202833fa50333a2952979b5a02056f8c96b28e460
---

# [IVisitPropertyAdapter<T0>](Unity.Properties.IVisitPropertyAdapter_1.md).Visit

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

Invoked when the visitor encounters specific `TValue` type with any container.
