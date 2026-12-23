---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Properties.PropertyVisitor.VisitSet.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Properties.PropertyVisitor.VisitSet.html"
source_sha256: 01de7fa7fbd345734029a185bdc8133594e86dfdad7b664f5e4a999c5a21c2ff
---

# [PropertyVisitor](Unity.Properties.PropertyVisitor.md).VisitSet

## Declaration

```csharp
protected void VisitSet(Property<TContainer,TSet> property,
ref TContainer container,
ref TSet value);
```

### Parameters

| Parameter | Description |
| --- | --- |
| property | The property providing access to the list. |
| container | The container being visited. |
| value | The list being visited. |

### Description

Called when visiting a specialized set property.
