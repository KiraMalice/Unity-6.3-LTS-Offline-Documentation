---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Properties.INamedProperties_1.TryGetProperty.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Properties.INamedProperties_1.TryGetProperty.html"
source_sha256: fdd268cd5aa2040443b51494654e875d7ce47cc55f1620ca3c9e3ff902511219
---

# [INamedProperties<T0>](Unity.Properties.INamedProperties_1.md).TryGetProperty

## Declaration

```csharp
public bool TryGetProperty(ref TContainer container,
string name,
out IProperty<TContainer> property);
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
