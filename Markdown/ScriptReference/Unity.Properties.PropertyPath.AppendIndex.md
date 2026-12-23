---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Properties.PropertyPath.AppendIndex.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Properties.PropertyPath.AppendIndex.html"
source_sha256: 26b690b1c603949773f908db53c9ec1650e2c1023265b1ecc36209d97504b120
---

# [PropertyPath](Unity.Properties.PropertyPath.md).AppendIndex

## Declaration

```csharp
public static Unity.Properties.PropertyPath AppendIndex(ref Unity.Properties.PropertyPath path,
int index);
```

### Parameters

| Parameter | Description |
| --- | --- |
| path | The [PropertyPath](Unity.Properties.PropertyPath.md) |
| index | The index to add. |

### Returns

**PropertyPath**
A new [PropertyPath](Unity.Properties.PropertyPath.md)

### Description

Returns a new [PropertyPath](Unity.Properties.PropertyPath.md) combining the given [PropertyPath](Unity.Properties.PropertyPath.md) and an index-type
[PropertyPathPart](Unity.Properties.PropertyPathPart.md).
