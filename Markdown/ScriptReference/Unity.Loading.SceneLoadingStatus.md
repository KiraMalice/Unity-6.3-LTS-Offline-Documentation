---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Loading.SceneLoadingStatus.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Loading.SceneLoadingStatus.html"
source_sha256: b5bc2becc7a85826801315e112a6ababac58e7813d7c6a916ccd34d7087bf728
---

# SceneLoadingStatus

enumeration

## Declaration

```csharp

```

### Description

The loading status of a [ContentSceneFile](Unity.Loading.ContentSceneFile.md). This is accessed by [ContentSceneFile.Status](Unity.Loading.ContentSceneFile.Status.md).

### Properties

| Property | Description |
| --- | --- |
| [InProgress](Unity.Loading.SceneLoadingStatus.InProgress.md) | The scene load is in progress. |
| [WaitingForIntegrate](Unity.Loading.SceneLoadingStatus.WaitingForIntegrate.md) | The asynchronous part of the scene loading is complete. You can now safely call ContentSceneFile.IntegrateAtEndOfFrame when you are ready to activate the scene. |
| [WillIntegrateNextFrame](Unity.Loading.SceneLoadingStatus.WillIntegrateNextFrame.md) | The scene will integrate at the end of the current frame. |
| [Complete](Unity.Loading.SceneLoadingStatus.Complete.md) | The scene has been loaded and integrated successfully. |
| [Failed](Unity.Loading.SceneLoadingStatus.Failed.md) | A failure occured in the scene loading process. See log for details. Be sure to still call ContentSceneFile.UnloadAtEndOfFrame to release internal resources. |
