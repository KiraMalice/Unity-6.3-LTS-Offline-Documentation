---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Properties.DelegateProperty_2.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Properties.DelegateProperty_2.html"
source_sha256: 56cdcbd9996a5d0a4cd7c522a526e0cff70dc8ef007b65a1f5af3c7a6be0b1ea
---

# DelegateProperty<T0,T1>

class in
Unity.Properties

/

Inherits from:[Unity.Properties.Property\_2](Unity.Properties.Property_2.md)

/

Implemented in:[UnityEngine.PropertiesModule](UnityEngine.PropertiesModule.md)

## Declaration

```csharp

```

### Description

Represents a value property.

A DelegateProperty\_2 is the default way to construct properties.

### Constructors

| Constructor | Description |
| --- | --- |
| [DelegateProperty\_2](Unity.Properties.DelegateProperty_2-ctor.md) | Initializes a new instance of the DelegateProperty\_2 class. |

### Inherited Members

### Properties

| Property | Description |
| --- | --- |
| [IsReadOnly](Unity.Properties.Property_2.IsReadOnly.md) | Gets a value indicating whether the property is read-only or not. |
| [Name](Unity.Properties.Property_2.Name.md) | Gets the name of the property. |

### Public Methods

| Method | Description |
| --- | --- |
| [Accept](Unity.Properties.Property_2.Accept.md) | Call this method to invoke IPropertyVisitor.Visit\_2 with the strongly typed container and value. |
| [DeclaredValueType](Unity.Properties.Property_2.DeclaredValueType.md) | Returns the declared value type of the property. |
| [GetAttribute](Unity.Properties.Property_2.GetAttribute.md) | Returns the first attribute of the given type. |
| [GetAttributes](Unity.Properties.Property_2.GetAttributes.md) | Returns all attribute of the given type. |
| [GetValue](Unity.Properties.Property_2.GetValue.md) | Returns the property value of a specified container. |
| [HasAttribute](Unity.Properties.Property_2.HasAttribute.md) | Returns true if the property has any attributes of the given type. |
| [SetValue](Unity.Properties.Property_2.SetValue.md) | Sets the property value of a specified container. |

### Protected Methods

| Method | Description |
| --- | --- |
| [AddAttribute](Unity.Properties.Property_2.AddAttribute.md) | Adds an attribute to the property. |
| [AddAttributes](Unity.Properties.Property_2.AddAttributes.md) | Adds a set of attributes to the property. |
