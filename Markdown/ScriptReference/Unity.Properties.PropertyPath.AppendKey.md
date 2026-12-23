---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Properties.PropertyPath.AppendKey.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Properties.PropertyPath.AppendKey.html"
source_sha256: a093800d0f145d6d0c18db855fa7ed1af9e0626a396cb2c9045451198c517c39
---

# [PropertyPath](Unity.Properties.PropertyPath.md).AppendKey

## Declaration

```csharp
public static Unity.Properties.PropertyPath AppendKey(ref Unity.Properties.PropertyPath path,
object key);
```

### Parameters

| Parameter | Description |
| --- | --- |
| path | The [PropertyPath](Unity.Properties.PropertyPath.md) |
| key | The key to add. |

### Returns

**PropertyPath**
A new [PropertyPath](Unity.Properties.PropertyPath.md)

### Description

Returns a new [PropertyPath](Unity.Properties.PropertyPath.md) combining the given [PropertyPath](Unity.Properties.PropertyPath.md) and an key-type
[PropertyPathPart](Unity.Properties.PropertyPathPart.md).
