---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SceneManagement.PrefabStageUtility.OpenPrefab.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SceneManagement.PrefabStageUtility.OpenPrefab.html"
source_sha256: 1fdf64b5eafaae2a2aa6681a6e8e19d979255a1c4bb1d29b957460a2ba4ce63a
---

# [PrefabStageUtility](SceneManagement.PrefabStageUtility.md).OpenPrefab

## Declaration

```csharp
public static SceneManagement.PrefabStage OpenPrefab(string prefabAssetPath);
```

## Declaration

```csharp
public static SceneManagement.PrefabStage OpenPrefab(string prefabAssetPath,
GameObject openedFromInstance);
```

## Declaration

```csharp
public static SceneManagement.PrefabStage OpenPrefab(string prefabAssetPath,
GameObject openedFromInstance,
SceneManagement.PrefabStage.Mode prefabStageMode);
```

### Parameters

| Parameter | Description |
| --- | --- |
| prefabAssetPath | File path for the Prefab Asset to open in Prefab Mode. |
| openedFromInstance | Opens Prefab Mode in context of this Prefab instance GameObject. |
| prefabStageMode | Mode that determines whether to open in isolation or in context. |

### Returns

**PrefabStage**
The opened PrefabStage.

### Description

Opens a Prefab Asset in Prefab Mode.

After opening Prefab Mode you can return to the main scenes by using [StageUtility.GoToMainStage](SceneManagement.StageUtility.GoToMainStage.md).
See also: [Editing in Prefab Mode](https://docs.unity3d.com/Manual/EditingInPrefabMode.html).
