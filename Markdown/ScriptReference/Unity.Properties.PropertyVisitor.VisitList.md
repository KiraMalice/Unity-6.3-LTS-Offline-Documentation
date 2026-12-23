---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Properties.PropertyVisitor.VisitList.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Properties.PropertyVisitor.VisitList.html"
source_sha256: 878eca89983b7e44c7267a44e231ba52701a5e0a84c14e8cd5856bba8a614711
---

# [PropertyVisitor](Unity.Properties.PropertyVisitor.md).VisitList

## Declaration

```csharp
protected void VisitList(Property<TContainer,TList> property,
ref TContainer container,
ref TList value);
```

### Parameters

| Parameter | Description |
| --- | --- |
| property | The property providing access to the list. |
| container | The container being visited. |
| value | The list being visited. |

### Description

Called when visiting a specialized list property.
