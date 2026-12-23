---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/MonoBehaviour.OnRenderImage.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/MonoBehaviour.OnRenderImage.html"
source_sha256: 1791632b0751cc10ec141f4a1f8c76b8178b55e72e1dffc67ba50978b500fd73
---

# [MonoBehaviour](MonoBehaviour.md).OnRenderImage(RenderTexture,RenderTexture)

[Switch to Manual](../Manual/class-MonoBehaviour.md "Go to MonoBehaviour Component in the Manual")

## Declaration

```csharp

```

### Parameters

| Parameter | Description |
| --- | --- |
| source | A [RenderTexture](RenderTexture.md) containing the source image. |
| destination | The [RenderTexture](RenderTexture.md) to update with the modified image. |

### Description

[Event function](../Manual/event-functions.md) that Unity calls after a [Camera](Camera.md) has finished rendering, that allows you to modify the Camera's final image.

In the Built-in Render Pipeline, Unity calls `OnRenderImage` on MonoBehaviours that are attached to the same GameObject as an enabled [Camera](Camera.md) component, after the Camera finished rendering. You can use `OnRenderImage` to create a fullscreen post-processing effect. These effects work by reading the pixels from the source image, using a Unity shader to modify the appearance of the pixels, and then rendering the result into the destination image. You would typically use [Graphics.Blit](Graphics.Blit.md) to perform these steps.  
  
If multiple scripts on the same Camera implement `OnRenderImage`, Unity calls them in the order that they appear in the Camera Inspector window, starting from the top. The `destination` of one operation is the `source` of the next one; internally, Unity creates one or more temporary RenderTextures to store these intermediate results.  
  
On Android, to avoid banding or to use alpha in fullscreen effects, set [PlayerSettings.use32BitDisplayBuffer](PlayerSettings-use32BitDisplayBuffer.md) to `true`.  
  
`OnRenderImage` is not supported in the Scriptable Render Pipeline. To create custom fullscreen effects in the Universal Render Pipeline (URP), use the [ScriptableRenderPass](https://docs.unity3d.com/Packages/com.unity.render-pipelines.universal@latest/index.html?subfolder=/api/UnityEngine.Rendering.Universal.ScriptableRenderPass.html) API. To create custom fullscreen effects in the High Definition Render Pipeline (HDRP), use a [Fullscreen Custom Pass](https://docs.unity3d.com/Packages/com.unity.render-pipelines.high-definition@latest/index.html?subfolder=/manual/Custom-Pass.html).  
  
For information about using Unity's pre-built post-processing effects, see [Post-processing](../Manual/PostProcessingOverview.md).

```csharp
using UnityEngine;

public class ExampleClass : MonoBehaviour
{
    // A Material with the Unity shader you want to process the image with
    public Material mat;

    void OnRenderImage(RenderTexture src, RenderTexture dest)
    {
        // Read pixels from the source RenderTexture, apply the material, copy the updated results to the destination RenderTexture
        Graphics.Blit(src, dest, mat);
    }
}
```
