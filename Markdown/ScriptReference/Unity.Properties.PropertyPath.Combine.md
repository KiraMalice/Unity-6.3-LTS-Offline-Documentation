---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Properties.PropertyPath.Combine.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Properties.PropertyPath.Combine.html"
source_sha256: 7020bfd2c90bfe47367fc5b09f5413032be0a134735bf13344a8de91ad927518
---

# [PropertyPath](Unity.Properties.PropertyPath.md).Combine

## Declaration

```csharp
public static Unity.Properties.PropertyPath Combine(ref Unity.Properties.PropertyPath path,
ref Unity.Properties.PropertyPath pathToAppend);
```

### Parameters

| Parameter | Description |
| --- | --- |
| path | The [PropertyPath](Unity.Properties.PropertyPath.md) |
| pathToAppend | The [PropertyPath](Unity.Properties.PropertyPath.md) to append. |

### Returns

**PropertyPath**
A new [PropertyPath](Unity.Properties.PropertyPath.md)

### Description

Returns a new [PropertyPath](Unity.Properties.PropertyPath.md) combining the parts of the two given [PropertyPath](Unity.Properties.PropertyPath.md).

---

## Declaration

```csharp
public static Unity.Properties.PropertyPath Combine(ref Unity.Properties.PropertyPath path,
string pathToAppend);
```

### Parameters

| Parameter | Description |
| --- | --- |
| path | The [PropertyPath](Unity.Properties.PropertyPath.md) |
| pathToAppend | The string path to append. |

### Returns

**PropertyPath**
A new [PropertyPath](Unity.Properties.PropertyPath.md)

### Description

Returns a new [PropertyPath](Unity.Properties.PropertyPath.md) combining the parts of the two given [PropertyPath](Unity.Properties.PropertyPath.md).
