---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.UxmlTypeAttributeDescription_1.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.UxmlTypeAttributeDescription_1.html"
source_sha256: 0c3b46ca7580a9a08cae16cce566fdabaa6ded091b573df8ef617a71717460eb
---

# UxmlTypeAttributeDescription<T0>

class in
UnityEngine.UIElements

/

Inherits from:[UIElements.TypedUxmlAttributeDescription\_1](UIElements.TypedUxmlAttributeDescription_1.md)

/

Implemented in:[UnityEngine.UIElementsModule](UnityEngine.UIElementsModule.md)

## Declaration

```csharp

```

### Description

Describes an XML `System.Type` attribute.

### Properties

| Property | Description |
| --- | --- |
| [defaultValueAsString](UIElements.UxmlTypeAttributeDescription_1-defaultValueAsString.md) | The default value for the attribute, as a string. |

### Constructors

| Constructor | Description |
| --- | --- |
| [UxmlTypeAttributeDescription\_1](UIElements.UxmlTypeAttributeDescription_1-ctor.md) | Constructor. |

### Public Methods

| Method | Description |
| --- | --- |
| [GetValueFromBag](UIElements.UxmlTypeAttributeDescription_1.GetValueFromBag.md) | Method that retrieves an attribute's value from an attribute bag. Returns it if it is found, otherwise return defaultValue. |
| [TryGetValueFromBag](UIElements.UxmlTypeAttributeDescription_1.TryGetValueFromBag.md) | Method that tries to retrieve an attribute's value from an attribute bag.. Returns true if it is found, otherwise returns false. |

### Inherited Members

### Properties

| Property | Description |
| --- | --- |
| [defaultValue](UIElements.TypedUxmlAttributeDescription_1-defaultValue.md) | The default value to be used for that specific attribute. |
| [defaultValueAsString](UIElements.TypedUxmlAttributeDescription_1-defaultValueAsString.md) | The string representation of the default value of the UXML attribute. |
| [name](UIElements.UxmlAttributeDescription-name.md) | The attribute name. |
| [obsoleteNames](UIElements.UxmlAttributeDescription-obsoleteNames.md) | A list of obsolete names for this attribute. |
| [restriction](UIElements.UxmlAttributeDescription-restriction.md) | Restrictions on the possible values of the attribute. |
| [type](UIElements.UxmlAttributeDescription-type.md) | Attribute type. |
| [typeNamespace](UIElements.UxmlAttributeDescription-typeNamespace.md) | Attribute namespace. |
| [use](UIElements.UxmlAttributeDescription-use.md) | Whether the attribute is optional, required or prohibited. |

### Protected Methods

| Method | Description |
| --- | --- |
| [GetValueFromBag](UIElements.UxmlAttributeDescription.GetValueFromBag.md) | Get the attribute value from the attribute bag. |
| [TryGetValueFromBag](UIElements.UxmlAttributeDescription.TryGetValueFromBag.md) | Tries to get the attribute value from the attribute bag. |
