---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Properties.ReflectedMemberProperty_2.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Properties.ReflectedMemberProperty_2.html"
source_sha256: 1d04adad5446ff65deafbbaf448827a8b3cb1a4ca76c0631ac0ee72e26c89c67
---

# ReflectedMemberProperty<T0,T1>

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

A ReflectedMemberProperty\_2 provides strongly typed access to an underlying FieldInfo or PropertyInfo object.

The implementation uses slow reflection calls internally. This is intended to be used as an intermediate solution for quick editor iteration.

### Constructors

| Constructor | Description |
| --- | --- |
| [ReflectedMemberProperty\_2](Unity.Properties.ReflectedMemberProperty_2-ctor.md) | Initializes a new ReflectedMemberProperty\_2 instance for the specified FieldInfo. |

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
