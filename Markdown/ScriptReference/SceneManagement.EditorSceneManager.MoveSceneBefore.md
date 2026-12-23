---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SceneManagement.EditorSceneManager.MoveSceneBefore.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SceneManagement.EditorSceneManager.MoveSceneBefore.html"
source_sha256: 077a65367d64663cbdcf70b037cc7780ef87169ad7882de158c83b18600a1660
---

# [EditorSceneManager](SceneManagement.EditorSceneManager.md).MoveSceneBefore

## Declaration

```csharp
public static void MoveSceneBefore(SceneManagement.Scene src,
SceneManagement.Scene dst);
```

### Parameters

| Parameter | Description |
| --- | --- |
| src | The Scene to move. |
| dst | The Scene which should come directly after the source Scene in the hierarchy. |

### Description

Allows you to reorder the Scenes currently open in the Hierarchy window. Moves the source Scene so it comes before the destination Scene.
