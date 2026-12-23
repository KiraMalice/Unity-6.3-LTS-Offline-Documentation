---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Properties.SetPropertyBagBase_2.TryGetProperty.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Properties.SetPropertyBagBase_2.TryGetProperty.html"
source_sha256: 42566fb8495ad4507c84b30d1e7cf8af4ea664e01a6c09754d4f4837c797d27e
---

# [SetPropertyBagBase<T0,T1>](Unity.Properties.SetPropertyBagBase_2.md).TryGetProperty

## Declaration

```csharp
public bool TryGetProperty(ref TSet container,
object key,
out IProperty<TSet> property);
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
