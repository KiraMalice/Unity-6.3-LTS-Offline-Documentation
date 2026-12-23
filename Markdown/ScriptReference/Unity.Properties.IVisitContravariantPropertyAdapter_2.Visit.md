---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Properties.IVisitContravariantPropertyAdapter_2.Visit.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Properties.IVisitContravariantPropertyAdapter_2.Visit.html"
source_sha256: f6b56602daa7471f3514c1bb9a943f4f8ce76269a07a39c90933e773064d1646
---

# [IVisitContravariantPropertyAdapter<T0,T1>](Unity.Properties.IVisitContravariantPropertyAdapter_2.md).Visit

## Declaration

```csharp
public void Visit(VisitContext<TContainer> context,
ref TContainer container,
TValue value);
```

### Parameters

| Parameter | Description |
| --- | --- |
| context | The context being visited. |
| container | The container being visited. |
| value | The value being visited. |

### Description

Invoked when the visitor encounters specific a `TContainer` and `TValue` pair.
