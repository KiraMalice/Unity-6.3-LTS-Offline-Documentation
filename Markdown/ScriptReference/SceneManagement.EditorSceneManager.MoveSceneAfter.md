---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SceneManagement.EditorSceneManager.MoveSceneAfter.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SceneManagement.EditorSceneManager.MoveSceneAfter.html"
source_sha256: ab1c269eaee67381720e2ea0024ed34f1f51d8293dbf285f2d1bfc13906cf500
---

# [EditorSceneManager](SceneManagement.EditorSceneManager.md).MoveSceneAfter

## Declaration

```csharp
public static void MoveSceneAfter(SceneManagement.Scene src,
SceneManagement.Scene dst);
```

### Parameters

| Parameter | Description |
| --- | --- |
| src | The Scene to move. |
| dst | The Scene which should come directly before the source Scene in the hierarchy. |

### Description

Allows you to reorder the Scenes currently open in the Hierarchy window. Moves the source Scene so it comes after the destination Scene.
