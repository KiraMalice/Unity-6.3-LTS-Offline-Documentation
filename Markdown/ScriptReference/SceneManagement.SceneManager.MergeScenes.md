---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SceneManagement.SceneManager.MergeScenes.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SceneManagement.SceneManager.MergeScenes.html"
source_sha256: c40a8ce69019741eafe18a487190977a2a20f752dec57dcf85b230be1569db42
---

# [SceneManager](SceneManagement.SceneManager.md).MergeScenes

## Declaration

```csharp
public static void MergeScenes(SceneManagement.Scene sourceScene,
SceneManagement.Scene destinationScene);
```

### Parameters

| Parameter | Description |
| --- | --- |
| sourceScene | The Scene that will be merged into the destination Scene. |
| destinationScene | Existing Scene to merge the source Scene into. |

### Description

This will merge the source Scene into the destinationScene.

This function merges the contents of the source Scene into the destination Scene, and
deletes the source Scene. All GameObjects at the root of the source Scene are moved to the
root of the destination Scene.  
**Note:** This function is destructive: The source Scene will be destroyed once the merge has
been completed.
