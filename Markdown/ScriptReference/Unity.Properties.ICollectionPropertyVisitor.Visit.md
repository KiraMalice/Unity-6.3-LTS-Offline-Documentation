---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Properties.ICollectionPropertyVisitor.Visit.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Properties.ICollectionPropertyVisitor.Visit.html"
source_sha256: fcc0be81b45899542c2283f2c7ea1cd96f66714eabf1558bfc83ea96549a4e4c
---

# [ICollectionPropertyVisitor](Unity.Properties.ICollectionPropertyVisitor.md).Visit

## Declaration

```csharp
public void Visit(Property<TContainer,TCollection> property,
ref TContainer container,
ref TCollection collection);
```

### Parameters

| Parameter | Description |
| --- | --- |
| property | The property being visited. |
| container | The container being visited. |
| collection | The collection value. |

### Description

Implement this method to accept visitation for a specialized collection property.

This method is invoked by ICollectionPropertyAccept\_1
