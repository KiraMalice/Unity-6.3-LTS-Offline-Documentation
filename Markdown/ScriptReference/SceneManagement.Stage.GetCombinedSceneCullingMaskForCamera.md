---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SceneManagement.Stage.GetCombinedSceneCullingMaskForCamera.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SceneManagement.Stage.GetCombinedSceneCullingMaskForCamera.html"
source_sha256: 6e949d725408d88dd0fb9faa94c01c90f52d6c9ca8bdcf8d9cb1743e89824e23
---

# [Stage](SceneManagement.Stage.md).GetCombinedSceneCullingMaskForCamera

## Declaration

```csharp
public ulong GetCombinedSceneCullingMaskForCamera();
```

### Returns

**ulong**
The combined Scene culling mask for this Stage. Unity uses this mask on the Scene view Camera for renderer filtering.

### Description

Gets the Scene culling mask from this Stage.

Depending on the currently open Stages, this can either be a Scene culling mask from a single Scene or a combined Scene culling mask from multiple Scenes. Unity uses the mask that this function returns on the Scene view Camera for renderer filtering.
