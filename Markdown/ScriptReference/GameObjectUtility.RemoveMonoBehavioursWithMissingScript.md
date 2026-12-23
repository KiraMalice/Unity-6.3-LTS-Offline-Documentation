---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GameObjectUtility.RemoveMonoBehavioursWithMissingScript.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GameObjectUtility.RemoveMonoBehavioursWithMissingScript.html"
source_sha256: 92db580760615c8d7dc5c3c5e59b3555876c75ecfb33317cf41fcb9395eafd25
---

# [GameObjectUtility](GameObjectUtility.md).RemoveMonoBehavioursWithMissingScript

## Declaration

```csharp
public static int RemoveMonoBehavioursWithMissingScript(GameObject go);
```

### Parameters

| Parameter | Description |
| --- | --- |
| go | The GameObject to remove MonoBehaviours with a missing script from. |

### Returns

**int**
The number of MonoBehaviours with a missing script that were removed.

### Description

Removes the MonoBehaviours with a missing script from the given GameObject.

Additional resources: [GameObjectUtility.GetMonoBehavioursWithMissingScriptCount](GameObjectUtility.GetMonoBehavioursWithMissingScriptCount.md).
