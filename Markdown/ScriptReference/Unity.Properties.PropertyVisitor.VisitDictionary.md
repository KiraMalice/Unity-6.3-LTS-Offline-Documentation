---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Properties.PropertyVisitor.VisitDictionary.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Properties.PropertyVisitor.VisitDictionary.html"
source_sha256: 994ebbc6eb91cf7adae44fde05fd94584f0bc0bbf548aa2b147224a9fff19ec5
---

# [PropertyVisitor](Unity.Properties.PropertyVisitor.md).VisitDictionary

## Declaration

```csharp
protected void VisitDictionary(Property<TContainer,TDictionary> property,
ref TContainer container,
ref TDictionary value);
```

### Parameters

| Parameter | Description |
| --- | --- |
| property | The property providing access to the dictionary. |
| container | The container being visited. |
| value | The dictionary being visited. |

### Description

Called when visiting a specialized dictionary property.
