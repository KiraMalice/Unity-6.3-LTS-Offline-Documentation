---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SceneManagement.EditorSceneManager.SceneManagerSetupRestoredCallback.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SceneManagement.EditorSceneManager.SceneManagerSetupRestoredCallback.html"
source_sha256: 39f99642dda4b7996c8e888d640114ba6ae3197b75c204e0fb35d8111d631a68
---

# [EditorSceneManager](SceneManagement.EditorSceneManager.md).SceneManagerSetupRestoredCallback

## Declaration

```csharp
public delegate void SceneManagerSetupRestoredCallback(Scene[] scenes);
```

### Parameters

| Parameter | Description |
| --- | --- |
| scenes | Scenes that has been opened. |

### Description

Callbacks of this type which have been added to the [sceneManagerSetupRestored](SceneManagement.EditorSceneManager-sceneManagerSetupRestored.md) event are called after [RestoreSceneManagerSetup](SceneManagement.EditorSceneManager.RestoreSceneManagerSetup.md) has been called.
