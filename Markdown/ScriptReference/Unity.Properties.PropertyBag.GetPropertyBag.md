---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Properties.PropertyBag.GetPropertyBag.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Properties.PropertyBag.GetPropertyBag.html"
source_sha256: f0d1989bc4724e7061b4acc6d34b205dba64a077709819472a9cbbb69355d01e
---

# [PropertyBag](Unity.Properties.PropertyBag.md).GetPropertyBag

## Declaration

```csharp
public static Unity.Properties.IPropertyBag GetPropertyBag(Type type);
```

### Parameters

| Parameter | Description |
| --- | --- |
| type | The container type to resolve the property bag for. |

### Returns

**IPropertyBag**
The resolved property bag.

### Description

Gets an interface to the PropertyBag\_1 for the given type.

The returned [IPropertyBag](Unity.Properties.IPropertyBag.md) can be used to get the strongly typed generic using the [IPropertyBag.Accept](Unity.Properties.IPropertyBag.Accept.md) interface method.

---

## Declaration

```csharp
public static IPropertyBag<TContainer> GetPropertyBag();
```

### Returns

**IPropertyBag<TContainer>**
The resolved property bag, strongly typed.

### Description

Gets the strongly typed PropertyBag\_1 for the given `TContainer`.
