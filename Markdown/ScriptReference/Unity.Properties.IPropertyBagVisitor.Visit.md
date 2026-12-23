---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Properties.IPropertyBagVisitor.Visit.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Properties.IPropertyBagVisitor.Visit.html"
source_sha256: d64b8aaba20ac6cddaa928a2b36489c3a3f0db7c761cb464de06d555167c2215
---

# [IPropertyBagVisitor](Unity.Properties.IPropertyBagVisitor.md).Visit

## Declaration

```csharp
public void Visit(IPropertyBag<TContainer> properties,
ref TContainer container);
```

### Parameters

| Parameter | Description |
| --- | --- |
| properties | The properties of the container. |
| container | The container being visited. |

### Description

Implement this method to accept visitation for a property bag and container.

This method is invoked by IPropertyBag\_1.Accept.
