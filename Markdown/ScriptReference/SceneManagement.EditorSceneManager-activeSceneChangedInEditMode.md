---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SceneManagement.EditorSceneManager-activeSceneChangedInEditMode.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SceneManagement.EditorSceneManager-activeSceneChangedInEditMode.html"
source_sha256: d6489f5cf9d10bd6f4813c671b71d297a67af1e0c2abe0a5b6a014ae10d47db9
---

# [EditorSceneManager](SceneManagement.EditorSceneManager.md).activeSceneChangedInEditMode

## Declaration

```csharp

```

### Parameters

| Parameter | Description |
| --- | --- |
| value | Previous active Scene and the new active Scene. |

### Description

Subscribe to this event to get notified when the active Scene has changed in Edit mode in the Editor.

This event is only sent in Edit mode. If the event is only needed during Play mode then use [SceneManager.activeSceneChanged](SceneManagement.SceneManager-activeSceneChanged.md).
