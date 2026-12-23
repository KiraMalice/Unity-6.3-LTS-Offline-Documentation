---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Properties.IndexedCollectionPropertyBag_2.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Properties.IndexedCollectionPropertyBag_2.html"
source_sha256: 846013dff391f2ea548a25eb89db0963a2da076c6a2e935c485e04d80e1de0e4
---

# IndexedCollectionPropertyBag<T0,T1>

class in
Unity.Properties

/

Inherits from:[Unity.Properties.PropertyBag\_1](Unity.Properties.PropertyBag_1.md)

/

Implemented in:[UnityEngine.PropertiesModule](UnityEngine.PropertiesModule.md)

  

Implements interfaces:[ICollectionPropertyBag<T0,T1>](Unity.Properties.ICollectionPropertyBag_2.md), [ICollectionPropertyBagAccept<T0>](Unity.Properties.ICollectionPropertyBagAccept_1.md), [IIndexedProperties<T0>](Unity.Properties.IIndexedProperties_1.md), [IListPropertyAccept<T0>](Unity.Properties.IListPropertyAccept_1.md), [IListPropertyBag<T0,T1>](Unity.Properties.IListPropertyBag_2.md), [IListPropertyBagAccept<T0>](Unity.Properties.IListPropertyBagAccept_1.md), [IPropertyBag](Unity.Properties.IPropertyBag.md), [IPropertyBag<T0>](Unity.Properties.IPropertyBag_1.md)

## Declaration

```csharp

```

### Description

An IPropertyBag\_1 implementation for a generic collection of elements which can be accessed by index. This is based on the IList\_1 interface.

### Public Methods

| Method | Description |
| --- | --- |
| [TryGetProperty](Unity.Properties.IndexedCollectionPropertyBag_2.TryGetProperty.md) | Gets the property associated with the specified index. |

### Protected Methods

| Method | Description |
| --- | --- |
| [InstantiateWithCount](Unity.Properties.IndexedCollectionPropertyBag_2.InstantiateWithCount.md) | Implement this method to provide custom type instantiation with a count value for the container type. |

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
