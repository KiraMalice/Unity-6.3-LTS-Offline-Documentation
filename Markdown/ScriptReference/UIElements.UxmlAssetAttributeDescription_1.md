---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.UxmlAssetAttributeDescription_1.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.UxmlAssetAttributeDescription_1.html"
source_sha256: 7eed0cf343a9a2c7726a7e285beb21b495a47a768c7863533419b0e861d42c65
---

# UxmlAssetAttributeDescription<T0>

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

Describes a UXML `Object` attribute referencing an asset in the project. In UXML, this is referenced as a string URI.

### Properties

| Property | Description |
| --- | --- |
| [defaultValueAsString](UIElements.UxmlAssetAttributeDescription_1-defaultValueAsString.md) | The default value for the attribute, as a string. |

### Constructors

| Constructor | Description |
| --- | --- |
| [UxmlAssetAttributeDescription\_1](UIElements.UxmlAssetAttributeDescription_1-ctor.md) | Constructor. |

### Public Methods

| Method | Description |
| --- | --- |
| [GetValueFromBag](UIElements.UxmlAssetAttributeDescription_1.GetValueFromBag.md) | Retrieves the value of this attribute from the attribute bag. Returns it if it is found, otherwise return null. |
| [TryGetValueFromBag](UIElements.UxmlAssetAttributeDescription_1.TryGetValueFromBag.md) | Attempts to retrieve the value of this attribute from the attribute bag and returns true if found, otherwise false. |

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
