---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Camera.OnRenderImage.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Camera.OnRenderImage.html"
source_sha256: 1a7ad8e1e6a1d79b4886d26e292a7683357846d4b808983c76385787512b19fd
---

# [Camera](Camera.md).OnRenderImage(RenderTexture,RenderTexture)

[Switch to Manual](../Manual/class-Camera.md "Go to Camera Component in the Manual")

## Declaration

```csharp

```

### Parameters

| Parameter | Description |
| --- | --- |
| source | A [RenderTexture](RenderTexture.md) containing the source image. |
| destination | The [RenderTexture](RenderTexture.md) to update with the modified image. |

### Description

[Event function](../Manual/event-functions.md) that Unity calls after a Camera has finished rendering, that allows you to modify the Camera's final image.

In the Built-in Render Pipeline, Unity calls `OnRenderImage` on MonoBehaviours that are attached to the same GameObject as an enabled [Camera](Camera.md) component, after the Camera finished rendering. You can use `OnRenderImage` to create a fullscreen post-processing effect. For a full description and code example, see [MonoBehaviour.OnRenderImage](MonoBehaviour.OnRenderImage.md).  
  
`OnRenderImage` is not supported in the Scriptable Render Pipeline. To create custom fullscreen effects in the Universal Render Pipeline (URP), use the [ScriptableRenderPass](https://docs.unity3d.com/Packages/com.unity.render-pipelines.universal@latest/index.html?subfolder=/api/UnityEngine.Rendering.Universal.ScriptableRenderPass.html) API. To create custom fullscreen effects in the High Definition Render Pipeline (HDRP), use a [Fullscreen Custom Pass](https://docs.unity3d.com/Packages/com.unity.render-pipelines.high-definition@latest/index.html?subfolder=/manual/Custom-Pass.html).
