---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Properties.IIndexedProperties_1.TryGetProperty.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Properties.IIndexedProperties_1.TryGetProperty.html"
source_sha256: 45df20945bf70da0be307328813328326b1e203356173d0e8ac242e3343f7d6f
---

# [IIndexedProperties<T0>](Unity.Properties.IIndexedProperties_1.md).TryGetProperty

## Declaration

```csharp
public bool TryGetProperty(ref TContainer container,
int index,
out IProperty<TContainer> property);
```

### Parameters

| Parameter | Description |
| --- | --- |
| container | The container hosting the data. |
| index | The index of the property to get. |
| property | When this method returns, contains the property associated with the specified index, if the name is found; otherwise, null. |

### Returns

**bool**
`true` if the IIndexedProperties\_1 contains a property for the specified index; otherwise, `false`.

### Description

Gets the property associated with the specified index.
