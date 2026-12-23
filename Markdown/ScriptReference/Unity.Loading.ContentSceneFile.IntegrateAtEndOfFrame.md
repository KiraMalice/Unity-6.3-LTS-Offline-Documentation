---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Loading.ContentSceneFile.IntegrateAtEndOfFrame.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Loading.ContentSceneFile.IntegrateAtEndOfFrame.html"
source_sha256: c5a67064e540258077a293f7e26de477fe84d6320132b45876321bfe8c6708ac
---

# [ContentSceneFile](Unity.Loading.ContentSceneFile.md).IntegrateAtEndOfFrame

## Declaration

```csharp
public void IntegrateAtEndOfFrame();
```

### Description

Calling this will cause the scene to integrate at the end of the frame.

It's unnecessary to call this if you set the Unity.Loading.ContentSceneParameters.AutoIntegrate property to true.
This should only be called when the [ContentSceneFile.Status](Unity.Loading.ContentSceneFile.Status.md) is [SceneLoadingStatus.WaitingForIntegrate](Unity.Loading.SceneLoadingStatus.WaitingForIntegrate.md).
