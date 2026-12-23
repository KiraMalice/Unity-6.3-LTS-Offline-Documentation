---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Properties.Property_2.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Properties.Property_2.html"
source_sha256: b5c3ef50d334e12ec3117c39c41e56cb33b5569987bcbbeab132f98a97bfd52d
---

# Property<T0,T1>

class in
Unity.Properties

/

Implemented in:[UnityEngine.PropertiesModule](UnityEngine.PropertiesModule.md)

  

Implements interfaces:[IProperty](Unity.Properties.IProperty.md), [IProperty<T0>](Unity.Properties.IProperty_1.md), [IPropertyAccept<T0>](Unity.Properties.IPropertyAccept_1.md)

## Declaration

```csharp

```

### Description

Base class for implementing properties. This is an abstract class.

A [IProperty](Unity.Properties.IProperty.md) is used as an accessor to the underlying data of a container.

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
