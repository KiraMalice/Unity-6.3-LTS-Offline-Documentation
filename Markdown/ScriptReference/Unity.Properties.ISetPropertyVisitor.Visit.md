---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Properties.ISetPropertyVisitor.Visit.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Properties.ISetPropertyVisitor.Visit.html"
source_sha256: e1947f33f8d2a04e1c2a263d8657fb89fec30099114b933539cfc45f7b586e16
---

# [ISetPropertyVisitor](Unity.Properties.ISetPropertyVisitor.md).Visit

## Declaration

```csharp
public void Visit(Property<TContainer,TSet> property,
ref TContainer container,
ref TSet set);
```

### Parameters

| Parameter | Description |
| --- | --- |
| property | The property being visited. |
| container | The container being visited. |
| set | The hash set value. |

### Description

Implement this method to accept visitation for a specialized set property.

This method is invoked by ISetPropertyAccept\_1
