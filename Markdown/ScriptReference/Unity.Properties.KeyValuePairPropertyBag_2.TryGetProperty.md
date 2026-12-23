---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Properties.KeyValuePairPropertyBag_2.TryGetProperty.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Properties.KeyValuePairPropertyBag_2.TryGetProperty.html"
source_sha256: 722ca5deee2b9eb200acce5313ce0b947db24d88aa3ce6b56a94b39319a939e4
---

# [KeyValuePairPropertyBag<T0,T1>](Unity.Properties.KeyValuePairPropertyBag_2.md).TryGetProperty

## Declaration

```csharp
public bool TryGetProperty(ref KeyValuePair<TKey,TValue> container,
string name,
out IProperty<KeyValuePair<TKey,TValue>> property);
```

### Parameters

| Parameter | Description |
| --- | --- |
| container | The container hosting the data. |
| name | The name of the property to get. |
| property | When this method returns, contains the property associated with the specified name, if the name is found; otherwise, null. |

### Returns

**bool**
`true` if the INamedProperties\_1 contains a property with the specified name; otherwise, `false`.

### Description

Gets the property associated with the specified name.
