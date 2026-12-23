---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Camera.OnRenderObject.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Camera.OnRenderObject.html"
source_sha256: 55fd764ebe54c6d317fc67306fa8819fc10b42e3585af5761d8dec37c48d6bd6
---

# [Camera](Camera.md).OnRenderObject()

[Switch to Manual](../Manual/class-Camera.md "Go to Camera Component in the Manual")

## Declaration

```csharp

```

### Description

OnRenderObject is called after camera has rendered the Scene.

This can be used to render your own objects using [Graphics.DrawMeshNow](Graphics.DrawMeshNow.md) or other functions.
This function is similar to [OnPostRender](Camera.OnPostRender.md), except OnRenderObject is called on any object
that has a script with the function; no matter if it's attached to a Camera or not.  
  
**Note**: `OnRenderObject` is called automatically by the Built-in Render Pipeline and Universal Render Piepline (URP) but not by the High-Definition Render Pipeline (HDRP). For equivalent functionality, use [RenderPipelineManager.endCameraRendering](Rendering.RenderPipelineManager-endCameraRendering.md) or a [ScriptableRenderPass](https://docs.unity3d.com/Packages/com.unity.render-pipelines.universal@latest/index.html?subfolder=/api/UnityEngine.Rendering.Universal.ScriptableRenderPass.html) in URP, or a [Custom Pass](https://docs.unity3d.com/Packages/com.unity.render-pipelines.high-definition@latest/index.html?subfolder=/manual/Custom-Pass.html) in HDRP.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    Mesh mainMesh;
    Mesh miniMapMesh;

    void OnRenderObject()
    {
        // Render different meshes for the object depending on whether
        // the main camera or minimap camera is viewing.
        if (Camera.current.name == "MiniMapcam")
        {
            Graphics.DrawMeshNow(miniMapMesh, transform.position, transform.rotation);
        }
        else
        {
            Graphics.DrawMeshNow(mainMesh, transform.position, transform.rotation);
        }
    }
}
```
