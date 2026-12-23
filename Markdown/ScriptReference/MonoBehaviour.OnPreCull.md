---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/MonoBehaviour.OnPreCull.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/MonoBehaviour.OnPreCull.html"
source_sha256: f72fd9604ddb91ef431d75f448b294250cac238eab8350c8c7cda3f36615ab9c
---

# [MonoBehaviour](MonoBehaviour.md).OnPreCull()

[Switch to Manual](../Manual/class-MonoBehaviour.md "Go to MonoBehaviour Component in the Manual")

## Declaration

```csharp

```

### Description

[Event function](../Manual/event-functions.md) that Unity calls before a [Camera](Camera.md) culls the scene.

In the Built-in Render Pipeline, Unity calls `OnPreCull` on MonoBehaviours that are attached to the same GameObject as an enabled [Camera](Camera.md) component, just before that Camera performs the culling operation that determines what it can see. Use `OnPreCull` to execute your own code at this point in the render loop; for example, you can change the Camera's settings before performing the culling operation, to affect what the Camera sees. `OnPreCull` can be a coroutine.  
  
For similar functionality that does not require the script to be on the same GameObject as a Camera component, refer to [Camera.onPreCull](Camera-onPreCull.md).  
  
**Note**: `OnPreCull` depends on the Built-in Render Pipeline and won't be called in projects using the Scriptable or Universal Render Pieplines. For similar functionality in the Scriptable Render Pipeline, refer to [RenderPipelineManager](Rendering.RenderPipelineManager.md).

```csharp
// Attach this to the same GameObject as a Camera component.
// This script inverts the view of the Camera, so that everything rendered by it is flipped

using UnityEngine;
using System.Collections;

public class ExampleClass : MonoBehaviour
{
    Camera cam;

    void Start()
    {
        cam = GetComponent<Camera>();
    }

    void OnPreCull()
    {
        cam.ResetWorldToCameraMatrix();
        cam.ResetProjectionMatrix();
        cam.projectionMatrix = cam.projectionMatrix * Matrix4x4.Scale(new Vector3(1, -1, 1));
    }

    void OnPreRender()
    {
        GL.invertCulling = true;
    }

    void OnPostRender()
    {
        GL.invertCulling = false;
    }
}
```

Additional resources: [Camera.onPreCull](Camera-onPreCull.md), [MonoBehaviour.OnPreRender](MonoBehaviour.OnPreRender.md), [MonoBehaviour.OnPostRender](MonoBehaviour.OnPostRender.md), [CommandBuffer](Rendering.CommandBuffer.md), [Extending the Built-in Render Pipeline using CommandBuffers](../Manual/GraphicsCommandBuffers.md).
