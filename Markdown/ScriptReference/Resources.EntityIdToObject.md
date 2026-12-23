---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Resources.EntityIdToObject.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Resources.EntityIdToObject.html"
source_sha256: 32352aefa3dcf27e29f953cb60de90b4e572da01fbcbd69ae9a62bdb88794fea
---

# [Resources](Resources.md).EntityIdToObject

## Declaration

```csharp
public static Object EntityIdToObject(EntityId entityId);
```

### Parameters

| Parameter | Description |
| --- | --- |
| entityId | EntityId of an Object. |

### Returns

**Object**
Resolved reference or null if the EntityId didn't match anything.

### Description

Translates an EntityId to an object reference.
