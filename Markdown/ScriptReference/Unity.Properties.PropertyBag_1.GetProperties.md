---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Properties.PropertyBag_1.GetProperties.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Properties.PropertyBag_1.GetProperties.html"
source_sha256: 1b0077314cea3f0aec5e33f15d8350d2ce3ce85a8c5dd4f621225de4d02b959e
---

# [PropertyBag<T0>](Unity.Properties.PropertyBag_1.md).GetProperties

## Declaration

```csharp
public PropertyCollection<TContainer> GetProperties();
```

### Returns

**PropertyCollection<TContainer>**
A PropertyCollection\_1 structure which can enumerate each property.

### Description

Implement this method to return a PropertyCollection\_1 that can enumerate through all properties for the `TContainer`.

---

## Declaration

```csharp
public PropertyCollection<TContainer> GetProperties(ref TContainer container);
```

### Parameters

| Parameter | Description |
| --- | --- |
| container | The container hosting the data. |

### Returns

**PropertyCollection<TContainer>**
A PropertyCollection\_1 structure which can enumerate each property.

### Description

Implement this method to return a PropertyCollection\_1 that can enumerate through all properties for the `TContainer`.
