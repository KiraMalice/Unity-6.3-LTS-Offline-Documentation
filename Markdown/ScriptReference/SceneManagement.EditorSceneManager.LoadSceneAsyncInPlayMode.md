---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SceneManagement.EditorSceneManager.LoadSceneAsyncInPlayMode.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SceneManagement.EditorSceneManager.LoadSceneAsyncInPlayMode.html"
source_sha256: 9c7f05c37aa1359fa13e22ec89aabcb7bbbad74a44b7ee17db751bfbfb16fb25
---

# [EditorSceneManager](SceneManagement.EditorSceneManager.md).LoadSceneAsyncInPlayMode

## Declaration

```csharp
public static AsyncOperation LoadSceneAsyncInPlayMode(string path,
SceneManagement.LoadSceneParameters parameters);
```

### Parameters

| Parameter | Description |
| --- | --- |
| path | Path to Scene to load. |
| parameters | Parameters to apply to loading. See [LoadSceneParameters](SceneManagement.LoadSceneParameters.md). |

### Returns

**AsyncOperation**
Use the [AsyncOperation](AsyncOperation.md) to determine if the operation has completed.

### Description

This method allows you to load a Scene during playmode in the editor, without requiring the Scene to be included in the [Build Settings](../Manual/BuildSettings.md) Scene list.

The use case for this is to emulate Asset bundles while loading scenes in play mode in the editor. When including a Scene in an asset bundle, you don't add the Scene to build settings. This means you can't load the Scene during play mode using the normal [LoadSceneAsync](SceneManagement.SceneManager.LoadSceneAsync.md) method. Using this method instead of [LoadSceneAsync](SceneManagement.SceneManager.LoadSceneAsync.md) allows you to load the Scene during play mode without requiring it to be in the Build Settings Scene list. This means your code needs to detect whether the game is [running in the editor](Application-isEditor.md) or not, and use this method (LoadSceneAsyncInPlayMode) when in the editor, and [LoadSceneAsync](SceneManagement.SceneManager.LoadSceneAsync.md) when in the built version.
