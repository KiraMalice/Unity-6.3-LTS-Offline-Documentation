---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Properties.TypeTraits.IsContainer.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Properties.TypeTraits.IsContainer.html"
source_sha256: 1e6847a75f4f91f9283477e29240675b5f3ed39ed72bebfe4b0f76ad60a12eb8
---

# [TypeTraits](Unity.Properties.TypeTraits.md).IsContainer

## Declaration

```csharp
public static bool IsContainer(Type type);
```

### Parameters

| Parameter | Description |
| --- | --- |
| type | The type to test. |

### Returns

**bool**
`true` if the given type is a container type; `false` otherwise.

### Description

Returns `true` if the given type can be treated as a container. i.e. not primitive, pointer, enum or string.
