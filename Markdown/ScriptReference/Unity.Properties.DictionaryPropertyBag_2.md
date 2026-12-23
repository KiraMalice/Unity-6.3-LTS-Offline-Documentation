---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Properties.DictionaryPropertyBag_2.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Properties.DictionaryPropertyBag_2.html"
source_sha256: ba2ea59d68ca6c9aaa99e52322557b935bfc6ed8f7f18f9cf62e0bed8f4afab1
---

# DictionaryPropertyBag<T0,T1>

class in
Unity.Properties

/

Inherits from:[Unity.Properties.KeyValueCollectionPropertyBag\_3](Unity.Properties.KeyValueCollectionPropertyBag_3.md)

/

Implemented in:[UnityEngine.PropertiesModule](UnityEngine.PropertiesModule.md)

## Declaration

```csharp

```

### Description

An IPropertyBag\_1 implementation for a Dictionary\_2 type.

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
