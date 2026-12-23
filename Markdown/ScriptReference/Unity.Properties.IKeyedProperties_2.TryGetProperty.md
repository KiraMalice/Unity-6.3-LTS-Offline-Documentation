---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Properties.IKeyedProperties_2.TryGetProperty.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Properties.IKeyedProperties_2.TryGetProperty.html"
source_sha256: 6d63fe11bfd1bc0119e2af048bfb8b447e50864e6971d96d495609d1e2f0fb96
---

# [IKeyedProperties<T0,T1>](Unity.Properties.IKeyedProperties_2.md).TryGetProperty

## Declaration

```csharp
public bool TryGetProperty(ref TContainer container,
TKey key,
out IProperty<TContainer> property);
```

### Parameters

| Parameter | Description |
| --- | --- |
| container | The container hosting the data. |
| key | The key to lookup. |
| property | When this method returns, contains the property associated with the specified name, if the name is found; otherwise, null. |

### Returns

**bool**
`true` if the INamedProperties\_1 contains a property with the specified name; otherwise, `false`.

### Description

Gets the property associated with the specified name.
