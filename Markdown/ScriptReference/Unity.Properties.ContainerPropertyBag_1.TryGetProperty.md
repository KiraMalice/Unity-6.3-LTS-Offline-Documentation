---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Properties.ContainerPropertyBag_1.TryGetProperty.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Properties.ContainerPropertyBag_1.TryGetProperty.html"
source_sha256: 2f3e9ecd0cb9c6d863fd8cecfc89d710340f1902f566f8f41b53253e8554b29b
---

# [ContainerPropertyBag<T0>](Unity.Properties.ContainerPropertyBag_1.md).TryGetProperty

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
