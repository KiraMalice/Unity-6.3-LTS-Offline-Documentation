---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Loading.ContentSceneParameters.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Loading.ContentSceneParameters.html"
source_sha256: 2f44eb24df62c243dc7479d0f4132cf3881c47934fb41ae4c8db631228b040e5
---

# ContentSceneParameters

struct in
Unity.Loading

/

Implemented in:[UnityEngine.ContentLoadModule](UnityEngine.ContentLoadModule.md)

## Declaration

```csharp

```

### Description

This struct collects all the [ContentLoadInterface.LoadSceneAsync](Unity.Loading.ContentLoadInterface.LoadSceneAsync.md) parameters in to a single place.

### Properties

| Property | Description |
| --- | --- |
| [autoIntegrate](Unity.Loading.ContentSceneParameters-autoIntegrate.md) | True if the scene should be automatically integrated after the load completes. If this is set to false, the user must call ContentSceneFile.IntegrateAtEndOfFrame when they are ready to integrate. |
| [loadSceneMode](Unity.Loading.ContentSceneParameters-loadSceneMode.md) | See LoadSceneMode. |
| [localPhysicsMode](Unity.Loading.ContentSceneParameters-localPhysicsMode.md) | See LocalPhysicsMode. |
