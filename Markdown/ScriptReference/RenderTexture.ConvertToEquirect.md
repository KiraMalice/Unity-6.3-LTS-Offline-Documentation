---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/RenderTexture.ConvertToEquirect.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/RenderTexture.ConvertToEquirect.html"
source_sha256: 9c3dad0c29f4c69b53e9681f04a625289e0baa15622ad5816fb9a70c73646868
---

# [RenderTexture](RenderTexture.md).ConvertToEquirect

[Switch to Manual](../Manual/class-RenderTexture.md "Go to RenderTexture Component in the Manual")

## Declaration

```csharp
public void ConvertToEquirect(RenderTexture equirect,
Camera.MonoOrStereoscopicEye eye);
```

### Parameters

| Parameter | Description |
| --- | --- |
| equirect | RenderTexture to render the equirect format to. |
| eye | A Camera eye corresponding to the left or right eye for stereoscopic rendering, or neither for monoscopic rendering. |

### Description

Converts the render texture to equirectangular format (both stereoscopic or monoscopic equirect).
The left eye will occupy the top half and the right eye will occupy the bottom. The monoscopic version will occupy the whole texture.
Texture dimension must be of type [TextureDimension.Cube](Rendering.TextureDimension.Cube.md).

```csharp
using UnityEngine;
using UnityEngine.Rendering;

public class CreateEquirect : MonoBehaviour
{
    public RenderTexture cubemap;
    public RenderTexture cubemap2;
    public RenderTexture equirect;
    public bool renderStereo = true;
    public float stereoSeparation = 0.064f;

    void LateUpdate()
    {
        //assume cubemap and cubemap2 are rendered using Camera.RenderToCubemap() for left/right eyes

        if (equirect == null)
            return;

        if (renderStereo)
        {
            cubemap.ConvertToEquirect(equirect, Camera.MonoOrStereoscopicEye.Left);
            cubemap2.ConvertToEquirect(equirect, Camera.MonoOrStereoscopicEye.Right);
        }
        else
        {
            cubemap.ConvertToEquirect(equirect, Camera.MonoOrStereoscopicEye.Mono);
        }
    }
}
```
