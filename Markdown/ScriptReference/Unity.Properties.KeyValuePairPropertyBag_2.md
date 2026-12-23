---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Properties.KeyValuePairPropertyBag_2.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Properties.KeyValuePairPropertyBag_2.html"
source_sha256: 880cbaa9756e3821e0ea7969dcfa68e4cfa967faf20e4495c647002797a91f92
---

# KeyValuePairPropertyBag<T0,T1>

class in
Unity.Properties

/

Inherits from:[Unity.Properties.PropertyBag\_1](Unity.Properties.PropertyBag_1.md)

/

Implemented in:[UnityEngine.PropertiesModule](UnityEngine.PropertiesModule.md)

  

Implements interfaces:[INamedProperties<T0>](Unity.Properties.INamedProperties_1.md)

## Declaration

```csharp

```

### Description

A IPropertyBag\_1 implementation for a generic key/value pair.

### Public Methods

| Method | Description |
| --- | --- |
| [TryGetProperty](Unity.Properties.KeyValuePairPropertyBag_2.TryGetProperty.md) | Gets the property associated with the specified name. |

### Inherited Members

### Properties

| Property | Description |
| --- | --- |
| [InstantiationKind](Unity.Properties.PropertyBag_1.InstantiationKind.md) | Implement this property and return true to provide custom type instantiation for the container type. |

### Public Methods

| Method | Description |
| --- | --- |
| [Accept](Unity.Properties.PropertyBag_1.Accept.md) | Accepts visitation from a specified ITypeVisitor. |
| [CreateInstance](Unity.Properties.PropertyBag_1.CreateInstance.md) | Creates and returns a new instance of TContainer. |
| [GetProperties](Unity.Properties.PropertyBag_1.GetProperties.md) | Implement this method to return a PropertyCollection\_1 that can enumerate through all properties for the TContainer. |
| [TryCreateInstance](Unity.Properties.PropertyBag_1.TryCreateInstance.md) | Tries to create a new instance of TContainer. |

### Protected Methods

| Method | Description |
| --- | --- |
| [Instantiate](Unity.Properties.PropertyBag_1.Instantiate.md) | Implement this method to provide custom type instantiation for the container type. |
