---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Loading.ContentSceneFile.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Loading.ContentSceneFile.html"
source_sha256: 5df08d0343499e9b2c0a03bf8fcc7e1b99af027a60e0d28b236108790f468839
---

# ContentSceneFile

struct in
Unity.Loading

/

Implemented in:[UnityEngine.ContentLoadModule](UnityEngine.ContentLoadModule.md)

## Declaration

```csharp

```

### Description

The handle returned from [ContentLoadInterface.LoadSceneAsync](Unity.Loading.ContentLoadInterface.LoadSceneAsync.md). You can use this handle to access the status and results of the load operation.

### Properties

| Property | Description |
| --- | --- |
| [IsValid](Unity.Loading.ContentSceneFile.IsValid.md) | Returns true if the ContentSceneFile handle is valid. A handle becomes invalid after the file is unloaded. |
| [Scene](Unity.Loading.ContentSceneFile.Scene.md) | The Scene object being loaded. This is accessible both before and after the load operation completes. |
| [Status](Unity.Loading.ContentSceneFile.Status.md) | The loading status of the scene. |

### Public Methods

| Method | Description |
| --- | --- |
| [IntegrateAtEndOfFrame](Unity.Loading.ContentSceneFile.IntegrateAtEndOfFrame.md) | Calling this will cause the scene to integrate at the end of the frame. |
| [UnloadAtEndOfFrame](Unity.Loading.ContentSceneFile.UnloadAtEndOfFrame.md) | Will trigger the scene to unload at the end of the frame. |
| [WaitForLoadCompletion](Unity.Loading.ContentSceneFile.WaitForLoadCompletion.md) | Blocks on the main thread until the load operation completes. This function can be slow and so should be used carefully to avoid frame rate stuttering. |
