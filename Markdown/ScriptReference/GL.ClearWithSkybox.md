---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GL.ClearWithSkybox.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GL.ClearWithSkybox.html"
source_sha256: 64a5cec39b33bfa8b5ed8a415b598e9e46c91ed3af4657489f5e3d41747eb381
---

# [GL](GL.md).ClearWithSkybox

## Declaration

```csharp
public static void ClearWithSkybox(bool clearDepth,
Camera camera);
```

### Parameters

| Parameter | Description |
| --- | --- |
| clearDepth | Should the depth buffer be cleared? |
| camera | Camera to get projection parameters and skybox from. |

### Description

Clear the current render buffer with camera's skybox.

This draws skybox into the screen or the active [RenderTexture](RenderTexture.md).
If the passed camera does not have custom [Skybox](Skybox.md) component,
the global skybox from [RenderSettings](RenderSettings.md) will be used.  
  
Additional resources: [GL.Clear](GL.Clear.md).
