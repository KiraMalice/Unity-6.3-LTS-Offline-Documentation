---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SceneManagement.PrefabStage.IsPartOfPrefabContents.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SceneManagement.PrefabStage.IsPartOfPrefabContents.html"
source_sha256: fd60e1877f014957956ba6a8a2f67a2c5a3f75a887e3e35dd88a7e39a27137a0
---

# [PrefabStage](SceneManagement.PrefabStage.md).IsPartOfPrefabContents

## Declaration

```csharp
public bool IsPartOfPrefabContents(GameObject gameObject);
```

### Parameters

| Parameter | Description |
| --- | --- |
| gameObject | The GameObject to check. |

### Returns

**bool**
True if the GameObject is part of the Prefab contents.

### Description

Returns true if the given GameObject is part of the loaded Prefab Asset contents in the Prefab stage.

Returns false for GameObjects that are part of the editing environment in the Prefab stage, or not part of the Prefab stage at all.
