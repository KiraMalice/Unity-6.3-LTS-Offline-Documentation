---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SceneManagement.PrefabOverride.FindApplyTargetAssetObject.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SceneManagement.PrefabOverride.FindApplyTargetAssetObject.html"
source_sha256: 80c6a0f6e5aa29e236c4c493ea83cddf2e2384f0b4d1a1597f4220fdfe1c5310
---

# [PrefabOverride](SceneManagement.PrefabOverride.md).FindApplyTargetAssetObject

## Declaration

```csharp
protected Object FindApplyTargetAssetObject(string prefabAssetPath);
```

### Parameters

| Parameter | Description |
| --- | --- |
| prefabAssetPath | The asset path of the Prefab Asset to apply to. |

### Returns

**Object**
The object inside the Prefab Asset affected by the override.

### Description

Finds the object in the Prefab Asset at the given path which will be applied to.
