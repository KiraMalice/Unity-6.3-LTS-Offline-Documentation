---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Properties.PropertyPath.AppendPart.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Properties.PropertyPath.AppendPart.html"
source_sha256: 0131f695b33946a1550211f1926a91041827fe21ee916a655bf485f855f731e1
---

# [PropertyPath](Unity.Properties.PropertyPath.md).AppendPart

## Declaration

```csharp
public static Unity.Properties.PropertyPath AppendPart(ref Unity.Properties.PropertyPath path,
ref Unity.Properties.PropertyPathPart part);
```

### Parameters

| Parameter | Description |
| --- | --- |
| path | The [PropertyPath](Unity.Properties.PropertyPath.md) |
| part | The part to add. |

### Returns

**PropertyPath**
A new [PropertyPath](Unity.Properties.PropertyPath.md)

### Description

Returns a new [PropertyPath](Unity.Properties.PropertyPath.md) combining the given [PropertyPath](Unity.Properties.PropertyPath.md) and [PropertyPathPart](Unity.Properties.PropertyPathPart.md).
