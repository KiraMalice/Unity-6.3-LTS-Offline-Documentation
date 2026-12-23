---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PrefabUtility.IsAddedGameObjectOverride.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PrefabUtility.IsAddedGameObjectOverride.html"
source_sha256: aad5372472d63ff4a9b4ace470e745e5a06512c280cfba99ac591d8be681e023
---

# [PrefabUtility](PrefabUtility.md).IsAddedGameObjectOverride

## Declaration

```csharp
public static bool IsAddedGameObjectOverride(GameObject gameObject);
```

### Parameters

| Parameter | Description |
| --- | --- |
| gameObject | The GameObject to check. |

### Returns

**bool**
True if the GameObject is an added GameObject.

### Description

Returns true if the given GameObject is added as a child to a Prefab instance as an override.

Returns true if the GameObject exists in the Prefab instance and not in the Prefab Asset. Returns false if the GameObject exists on the Prefab Asset too, or if it’s a child of a regular GameObject which is not a part of a Prefab instance.
