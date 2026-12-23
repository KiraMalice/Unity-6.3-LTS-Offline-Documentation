---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Properties.SetPropertyBagBase_2.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Properties.SetPropertyBagBase_2.html"
source_sha256: 8fb8ce54adfe98cbdf90c4a593e878de262a1715645f6f846af30a1d3664d750
---

# SetPropertyBagBase<T0,T1>

class in
Unity.Properties

/

Inherits from:[Unity.Properties.PropertyBag\_1](Unity.Properties.PropertyBag_1.md)

/

Implemented in:[UnityEngine.PropertiesModule](UnityEngine.PropertiesModule.md)

  

Implements interfaces:[ICollectionPropertyBag<T0,T1>](Unity.Properties.ICollectionPropertyBag_2.md), [ICollectionPropertyBagAccept<T0>](Unity.Properties.ICollectionPropertyBagAccept_1.md), [IKeyedProperties<T0,T1>](Unity.Properties.IKeyedProperties_2.md), [IPropertyBag](Unity.Properties.IPropertyBag.md), [IPropertyBag<T0>](Unity.Properties.IPropertyBag_1.md), [ISetPropertyAccept<T0>](Unity.Properties.ISetPropertyAccept_1.md), [ISetPropertyBag<T0,T1>](Unity.Properties.ISetPropertyBag_2.md), [ISetPropertyBagAccept<T0>](Unity.Properties.ISetPropertyBagAccept_1.md)

## Declaration

```csharp

```

### Description

A IPropertyBag\_1 implementation for a generic set of elements using the ISet\_1 interface.

### Public Methods

| Method | Description |
| --- | --- |
| [TryGetProperty](Unity.Properties.SetPropertyBagBase_2.TryGetProperty.md) | Gets the property associated with the specified name. |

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
