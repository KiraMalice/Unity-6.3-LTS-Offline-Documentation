---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.UxmlTypeReferenceAttribute.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.UxmlTypeReferenceAttribute.html"
source_sha256: 84d9da31d4125c189af369ee69879b4177c9be372c536053dd08e3ef5c0ee08d
---

# UxmlTypeReferenceAttribute

class in
UnityEngine.UIElements

/

Inherits from:[PropertyAttribute](PropertyAttribute.md)

/

Implemented in:[UnityEngine.UIElementsModule](UnityEngine.UIElementsModule.md)

## Declaration

```csharp

```

### Description

Provides information about the expected type when applied to a Type field or property that has the [UxmlAttributeAttribute](UIElements.UxmlAttributeAttribute.md) attribute.

When defining a Type field or property with the [UxmlAttributeAttribute](UIElements.UxmlAttributeAttribute.md) in Unity, you can use the UxmlTypeReference
attribute to specify the base type that the value should inherit from.
This allows you to provide additional information about the expected type of the value and helps Unity ensure that the
correct type is assigned to the attribute.
  
  
The following example creates a custom control and restricts the attribute type to only accept values that are derived from [VisualElement](UIElements.VisualElement.md):

```csharp
using System;
using UnityEngine.UIElements;

[UxmlElement]
public partial class TypeRestrictionExample : VisualElement
{
    [UxmlAttribute, UxmlTypeReference(typeof(VisualElement))]
    public Type elementType { get; set; }
}
```

### Properties

| Property | Description |
| --- | --- |
| [baseType](UIElements.UxmlTypeReferenceAttribute-baseType.md) | The base type that the value inherits from. |

### Constructors

| Constructor | Description |
| --- | --- |
| [UxmlTypeReferenceAttribute](UIElements.UxmlTypeReferenceAttribute-ctor.md) | Provides information about the expected type when applied to a Type field or property that has the UxmlAttributeAttribute attribute. |

### Inherited Members

### Properties

| Property | Description |
| --- | --- |
| [applyToCollection](PropertyAttribute-applyToCollection.md) | Makes attribute affect collections instead of their items. |
| [order](PropertyAttribute-order.md) | Optional field to specify the order that multiple DecorationDrawers should be drawn in. |
