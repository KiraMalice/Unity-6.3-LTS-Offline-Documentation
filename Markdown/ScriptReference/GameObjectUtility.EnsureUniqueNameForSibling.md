---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GameObjectUtility.EnsureUniqueNameForSibling.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GameObjectUtility.EnsureUniqueNameForSibling.html"
source_sha256: 684b73fef101d4a35913e7cbe543cd7ed69151ac7e8dfce77a9c8172c762cacd
---

# [GameObjectUtility](GameObjectUtility.md).EnsureUniqueNameForSibling

## Declaration

```csharp
public static void EnsureUniqueNameForSibling(GameObject self);
```

### Parameters

| Parameter | Description |
| --- | --- |
| self | The GameObject whose name you want to ensure is unique. |

### Description

You can use this method *after* parenting one GameObject to another to ensure the child GameObject has a unique name compared to its siblings in the hierarchy.

If the GameObject already has a unique name compared to its siblings, its name will remain unchanged. If the GameObject has the same name as one of its siblings, Unity will rename it to a unique name by using an incremental number after the GameObject’s current name. This is useful when trying to avoid duplicate naming.  
  
Additional resources: [GameObjectUtility.GetUniqueNameForSibling](GameObjectUtility.GetUniqueNameForSibling.md), [ObjectNames.GetUniqueName](ObjectNames.GetUniqueName.md).
