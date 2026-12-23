---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GL.Clear.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GL.Clear.html"
source_sha256: 1896d34838a983ef10633ec0e3e8933b67149bc05acb6d6361a9f72f622aa3f2
---

# [GL](GL.md).Clear

## Declaration

```csharp
public static void Clear(bool clearDepth,
bool clearColor,
Color backgroundColor,
float depth = 1.0f);
```

### Parameters

| Parameter | Description |
| --- | --- |
| clearDepth | Should the depth buffer be cleared? |
| clearColor | Should the color buffer be cleared? |
| backgroundColor | The color to clear with, used only if `clearColor` is `true`. |
| depth | The depth to clear the z-buffer with, used only if `clearDepth` is `true`. The valid range is from 0 (near plane) to 1 (far plane). The value is graphics API agnostic: the abstraction layer will convert the value to match the convention of the current graphics API. |

### Description

Clear the current render buffer.

This clears the screen or the active [RenderTexture](RenderTexture.md) you are drawing into. The cleared
area is limited by the active viewport. This operation might alter the model/view/projection matrices.  
  
In most cases, a Camera will already be configured to clear the screen or [RenderTexture](RenderTexture.md) and you will not need to
perform this operation manually.  
  
Additional resources: [GL.ClearWithSkybox](GL.ClearWithSkybox.md).
