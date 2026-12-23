---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Properties.PropertyBag_1.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Properties.PropertyBag_1.html"
source_sha256: 6afd8160f2232280140f8b3a1162e3f6af0e756077f0bf839de46c15394aaef0
---

# PropertyBag<T0>

class in
Unity.Properties

/

Implemented in:[UnityEngine.PropertiesModule](UnityEngine.PropertiesModule.md)

  

Implements interfaces:[IPropertyBag](Unity.Properties.IPropertyBag.md), [IPropertyBag<T0>](Unity.Properties.IPropertyBag_1.md)

## Declaration

```csharp

```

### Description

Base class for implementing a property bag for a specified container type. This is an abstract class.

This is used as the base class internally and should NOT be extended.  
  
 When implementing custom property bags use:
" ContainerPropertyBag\_1.
" IndexedCollectionPropertyBag\_2.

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
