---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Properties.PropertyPath.AppendName.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Properties.PropertyPath.AppendName.html"
source_sha256: 625f937effc3cc96bf5cd7bf5793c0038f3d466eaeb4c0aabfe4d42be3c5b390
---

# [PropertyPath](Unity.Properties.PropertyPath.md).AppendName

## Declaration

```csharp
public static Unity.Properties.PropertyPath AppendName(ref Unity.Properties.PropertyPath path,
string name);
```

### Parameters

| Parameter | Description |
| --- | --- |
| path | The [PropertyPath](Unity.Properties.PropertyPath.md) |
| name | The part name to add. |

### Returns

**PropertyPath**
A new [PropertyPath](Unity.Properties.PropertyPath.md)

### Description

Returns a new [PropertyPath](Unity.Properties.PropertyPath.md) combining the given [PropertyPath](Unity.Properties.PropertyPath.md) and an name-type
[PropertyPathPart](Unity.Properties.PropertyPathPart.md).
