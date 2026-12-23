---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Properties.IPropertyVisitor.Visit.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Properties.IPropertyVisitor.Visit.html"
source_sha256: a7001002c2236cdf3d5f2cb416c8c168ef9ae108cfd3c98fdcbeec1f5b2ede25
---

# [IPropertyVisitor](Unity.Properties.IPropertyVisitor.md).Visit

## Declaration

```csharp
public void Visit(Property<TContainer,TValue> property,
ref TContainer container);
```

### Parameters

| Parameter | Description |
| --- | --- |
| property | The property being visited. |
| container | The container being visited. |

### Description

Implement this method to accept visitation for a specific property.

This method is invoked by IPropertyAccept\_1
