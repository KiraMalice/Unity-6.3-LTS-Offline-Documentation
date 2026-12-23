---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SceneManagement.EditorSceneManager.LoadSceneInPlayMode.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SceneManagement.EditorSceneManager.LoadSceneInPlayMode.html"
source_sha256: e8d21b42e455a752fb463bf6166f1f87cfa36e638307ef6809dbc825f97905d9
---

# [EditorSceneManager](SceneManagement.EditorSceneManager.md).LoadSceneInPlayMode

## Declaration

```csharp
public static SceneManagement.Scene LoadSceneInPlayMode(string path,
SceneManagement.LoadSceneParameters parameters);
```

### Parameters

| Parameter | Description |
| --- | --- |
| path | Path to Scene to load. |
| parameters | Parameters used to load the Scene [LoadSceneParameters](SceneManagement.LoadSceneParameters.md). |

### Returns

**Scene**
Scene that is loading.

### Description

This method allows you to load a Scene during playmode in the editor, without requiring the Scene to be included in the [Build Settings](../Manual/BuildSettings.md) Scene list.

The use case for this is to emulate Asset bundles while loading scenes in play mode in the editor. When including a scene in an asset bundle, you don't add the scene to build settings. This means you can't load the scene during play mode using the normal [LoadScene](SceneManagement.SceneManager.LoadSceneAsync.md) method. Using this method instead of [LoadScene](SceneManagement.SceneManager.LoadSceneAsync.md) allows you to load the scene during play mode without requiring it to be in the Build Settings scene list. This means your code needs to detect whether the game is [running in the editor](Application-isEditor.md) or not, and use this method (LoadSceneInPlayMode) when in the editor, and [LoadScene](SceneManagement.SceneManager.LoadScene.md) when in the built version.  
  
Note that this function behaves the same as [SceneManager.LoadScene](SceneManagement.SceneManager.LoadScene.md) meaning that the load does not happen immedately but is guarantee to complete in the next frame. This behavior also means that the Scene that is returned has its state set to Loading.
