---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Properties.PropertyVisitor.VisitProperty.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Properties.PropertyVisitor.VisitProperty.html"
source_sha256: ab9e0199563229360e2eaf5b40000aedd3335a4ef4d636584be4d0f7d18dd5cd
---

# [PropertyVisitor](Unity.Properties.PropertyVisitor.md).VisitProperty

## Declaration

```csharp
protected void VisitProperty(Property<TContainer,TValue> property,
ref TContainer container,
ref TValue value);
```

### Parameters

| Parameter | Description |
| --- | --- |
| property | The property providing access to the value. |
| container | The container being visited. |
| value | The value being visited. |

### Description

Called when visiting any leaf property with no specialized handling.
