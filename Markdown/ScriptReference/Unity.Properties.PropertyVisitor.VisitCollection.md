---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Properties.PropertyVisitor.VisitCollection.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Properties.PropertyVisitor.VisitCollection.html"
source_sha256: de88fae30ddde7801156938b845548798377b77ad6af291df950f60892727eb1
---

# [PropertyVisitor](Unity.Properties.PropertyVisitor.md).VisitCollection

## Declaration

```csharp
protected void VisitCollection(Property<TContainer,TCollection> property,
ref TContainer container,
ref TCollection value);
```

### Parameters

| Parameter | Description |
| --- | --- |
| property | The property providing access to the collection. |
| container | The container being visited. |
| value | The collection being visited. |

### Description

Called when visiting any non-specialized collection property.

When visiting a specialized collection the appropriate method will be called.
\* [[VisitList{TContainer, TList, TElement}]]
