---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Properties.ContainerPropertyBag_1.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Properties.ContainerPropertyBag_1.html"
source_sha256: 663397e668b2bb7fe9c647fc2a527a89bcf77d8a2c275189d6a5e0de4741c11a
---

# ContainerPropertyBag<T0>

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

Base class for implementing a static property bag for a specified container type. This is an abstract class.

A ContainerPropertyBag\_1 is used to describe and traverse the properties for a specified `TContainer` type.  
  
 In order for properties to operate on a type, a ContainerPropertyBag\_1 must exist and be pre-registered for that type.  
  
 \_NOTE\_ In editor use cases property bags can be generated dynamically through reflection. (see Unity.Properties.Reflection)

### Public Methods

| Method | Description |
| --- | --- |
| [TryGetProperty](Unity.Properties.ContainerPropertyBag_1.TryGetProperty.md) | Gets the property associated with the specified name. |

### Protected Methods

| Method | Description |
| --- | --- |
| [AddProperty](Unity.Properties.ContainerPropertyBag_1.AddProperty.md) | Adds a Property\_2 to the property bag. |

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
