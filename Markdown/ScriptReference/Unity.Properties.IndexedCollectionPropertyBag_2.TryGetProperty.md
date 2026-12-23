---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Properties.IndexedCollectionPropertyBag_2.TryGetProperty.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Properties.IndexedCollectionPropertyBag_2.TryGetProperty.html"
source_sha256: b22af4c882e739a9405a14924c3e2f6ccb24091e0f4d6786618872a90e040616
---

# [IndexedCollectionPropertyBag<T0,T1>](Unity.Properties.IndexedCollectionPropertyBag_2.md).TryGetProperty

## Declaration

```csharp
public bool TryGetProperty(ref TList container,
int index,
out IProperty<TList> property);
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
