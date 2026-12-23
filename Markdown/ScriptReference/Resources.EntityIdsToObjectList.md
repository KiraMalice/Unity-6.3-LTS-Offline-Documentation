---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Resources.EntityIdsToObjectList.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Resources.EntityIdsToObjectList.html"
source_sha256: e90fad7502b3ec890117b263c2c08f4457df1feb0824a72cfc96c00c0ea697f6
---

# [Resources](Resources.md).EntityIdsToObjectList

## Declaration

```csharp
public static void EntityIdsToObjectList(NativeArray<EntityId> entityIds,
List<Object> objects);
```

### Parameters

| Parameter | Description |
| --- | --- |
| entityIds | IDs of Object instances. |
| objects | List of resolved object references, **entityIds** and **objects** that are of the same length and in the same order, and the list is resized if needed. Missing objects are null. |

### Description

Translates an array of entity IDs to a list of Object references.

This is similar to [EntityIdToObject](Resources.EntityIdToObject.md) but resolves several IDs at once.
