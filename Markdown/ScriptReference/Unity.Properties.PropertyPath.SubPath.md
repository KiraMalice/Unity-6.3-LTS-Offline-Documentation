---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Properties.PropertyPath.SubPath.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Properties.PropertyPath.SubPath.html"
source_sha256: 4806fd9456cca24baa5371e1de6f7178c1724ef8bf71030fb071c3e3f510252f
---

# [PropertyPath](Unity.Properties.PropertyPath.md).SubPath

## Declaration

```csharp
public static Unity.Properties.PropertyPath SubPath(ref Unity.Properties.PropertyPath path,
int startIndex);
```

### Parameters

| Parameter | Description |
| --- | --- |
| path | The [PropertyPath](Unity.Properties.PropertyPath.md) |
| startIndex | The zero-based index where the sub path should start. |

### Returns

**PropertyPath**
A new [PropertyPath](Unity.Properties.PropertyPath.md)

### Description

Returns a new [PropertyPath](Unity.Properties.PropertyPath.md) containing the [PropertyPathPart](Unity.Properties.PropertyPathPart.md) starting at the given
start index.

---

## Declaration

```csharp
public static Unity.Properties.PropertyPath SubPath(ref Unity.Properties.PropertyPath path,
int startIndex,
int length);
```

### Parameters

| Parameter | Description |
| --- | --- |
| path | The [PropertyPath](Unity.Properties.PropertyPath.md) |
| startIndex | The zero-based index where the sub path should start. |
| length | The number of parts to include. |

### Returns

**PropertyPath**
A new [PropertyPath](Unity.Properties.PropertyPath.md)

### Description

Returns a new [PropertyPath](Unity.Properties.PropertyPath.md) containing the given number of [PropertyPathPart](Unity.Properties.PropertyPathPart.md)
starting at the given start index.
