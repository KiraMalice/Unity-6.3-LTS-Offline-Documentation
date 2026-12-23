---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Loading.ContentSceneFile.UnloadAtEndOfFrame.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Loading.ContentSceneFile.UnloadAtEndOfFrame.html"
source_sha256: 190620cbba1358cd7ee1d141645f3e9da2d995990967d83bd80dff1c847661a6
---

# [ContentSceneFile](Unity.Loading.ContentSceneFile.md).UnloadAtEndOfFrame

## Declaration

```csharp
public bool UnloadAtEndOfFrame();
```

### Returns

**bool**
True if successful. False if the scene is not in a state that can be unloaded.

### Description

Will trigger the scene to unload at the end of the frame.

This must be called on a [ContentSceneFile](Unity.Loading.ContentSceneFile.md) even if the status is [SceneLoadingStatus.Failed](Unity.Loading.SceneLoadingStatus.Failed.md) in order to release internal resources.  
  
The call will fail if the scene is not in an unloadable state. For example, it is actively being loaded or unloaded.
