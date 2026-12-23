---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Properties.ArrayPropertyBag_1.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Properties.ArrayPropertyBag_1.html"
source_sha256: b0d536328c7c26603148fab68d1a24b3f81aa7acdeb6ad1c9b60c147666b5214
---

# ArrayPropertyBag<T0>

class in
Unity.Properties

/

Inherits from:[Unity.Properties.IndexedCollectionPropertyBag\_2](Unity.Properties.IndexedCollectionPropertyBag_2.md)

/

Implemented in:[UnityEngine.PropertiesModule](UnityEngine.PropertiesModule.md)

## Declaration

```csharp

```

### Description

An IPropertyBag\_1 implementation for a built in array of `TElement`.

### Inherited Members

### Properties

| Property | Description |
| --- | --- |
| [InstantiationKind](Unity.Properties.PropertyBag_1.InstantiationKind.md) | Implement this property and return true to provide custom type instantiation for the container type. |

### Public Methods

| Method | Description |
| --- | --- |
| [TryGetProperty](Unity.Properties.IndexedCollectionPropertyBag_2.TryGetProperty.md) | Gets the property associated with the specified index. |
| [Accept](Unity.Properties.PropertyBag_1.Accept.md) | Accepts visitation from a specified ITypeVisitor. |
| [CreateInstance](Unity.Properties.PropertyBag_1.CreateInstance.md) | Creates and returns a new instance of TContainer. |
| [GetProperties](Unity.Properties.PropertyBag_1.GetProperties.md) | Implement this method to return a PropertyCollection\_1 that can enumerate through all properties for the TContainer. |
| [TryCreateInstance](Unity.Properties.PropertyBag_1.TryCreateInstance.md) | Tries to create a new instance of TContainer. |

### Protected Methods

| Method | Description |
| --- | --- |
| [InstantiateWithCount](Unity.Properties.IndexedCollectionPropertyBag_2.InstantiateWithCount.md) | Implement this method to provide custom type instantiation with a count value for the container type. |
| [Instantiate](Unity.Properties.PropertyBag_1.Instantiate.md) | Implement this method to provide custom type instantiation for the container type. |
