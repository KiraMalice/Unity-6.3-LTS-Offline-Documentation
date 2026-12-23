---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Properties.IVisitPropertyAdapter.Visit.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Properties.IVisitPropertyAdapter.Visit.html"
source_sha256: 4174120b0a6e2161e18509d55a9529eeea2666fdc604cd96b81bfb0e6308e862
---

# [IVisitPropertyAdapter](Unity.Properties.IVisitPropertyAdapter.md).Visit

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

Invoked when the visitor encounters any property.
