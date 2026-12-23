---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Properties.IVisitContravariantPropertyAdapter_1.Visit.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Properties.IVisitContravariantPropertyAdapter_1.Visit.html"
source_sha256: 659292e4e227079132466e59623ce2319aabb101d3ab4fdfa29c5425c82b0799
---

# [IVisitContravariantPropertyAdapter<T0>](Unity.Properties.IVisitContravariantPropertyAdapter_1.md).Visit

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

Invoked when the visitor encounters specific `TValue` type with any container.
