---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Properties.IPropertyBag_1.GetProperties.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Properties.IPropertyBag_1.GetProperties.html"
source_sha256: 47c3561556725ed2d60685497fa30d7ede2f17ff06ae7604d5eee3a57034d08a
---

# [IPropertyBag<T0>](Unity.Properties.IPropertyBag_1.md).GetProperties

## Declaration

```csharp
public PropertyCollection<TContainer> GetProperties();
```

### Returns

**PropertyCollection<TContainer>**
A IEnumerator\_1 structure for all properties.

### Description

Returns an enumerator that iterates through all static properties for the type.

This should return a subset properties returned by GetProperties.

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
A IEnumerator\_1 structure for all properties.

### Description

Returns an enumerator that iterates through all static and dynamic properties for the given container.

This should return all static properties returned by GetProperties in addition to any dynamic properties.
If the container is a collection type all elements will be iterated.
