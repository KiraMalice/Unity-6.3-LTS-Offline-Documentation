---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Properties.PropertyPath.AppendProperty.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Properties.PropertyPath.AppendProperty.html"
source_sha256: 1374f17f751f3098aad80f1bdd9dfe87e9346b15157f7eccaaffc3b2224ff324
---

# [PropertyPath](Unity.Properties.PropertyPath.md).AppendProperty

## Declaration

```csharp
public static Unity.Properties.PropertyPath AppendProperty(ref Unity.Properties.PropertyPath path,
Unity.Properties.IProperty property);
```

### Parameters

| Parameter | Description |
| --- | --- |
| path | The [PropertyPath](Unity.Properties.PropertyPath.md) |
| property | The property to add. |

### Returns

**PropertyPath**
A new [PropertyPath](Unity.Properties.PropertyPath.md)

### Description

Returns a new [PropertyPath](Unity.Properties.PropertyPath.md) combining the given [PropertyPath](Unity.Properties.PropertyPath.md) and a [PropertyPathPart](Unity.Properties.PropertyPathPart.md)
whose type will be based on the property interfaces.
