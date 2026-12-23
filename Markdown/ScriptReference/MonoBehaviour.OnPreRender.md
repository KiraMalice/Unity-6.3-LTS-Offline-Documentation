---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/MonoBehaviour.OnPreRender.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/MonoBehaviour.OnPreRender.html"
source_sha256: 97bcb155586a19a023e648a2309764e926eb9fe66af1f22f6ebb790164251d41
---

# [MonoBehaviour](MonoBehaviour.md).OnPreRender()

[Switch to Manual](../Manual/class-MonoBehaviour.md "Go to MonoBehaviour Component in the Manual")

## Declaration

```csharp

```

### Description

[Event function](../Manual/event-functions.md) that Unity calls before a [Camera](Camera.md) renders the scene.

In the Built-in Render Pipeline, Unity calls `OnPreRender` on MonoBehaviours that are attached to the same GameObject as an enabled [Camera](Camera.md) component, just before that Camera renders the scene. Use `OnPreRender` to execute your own code at this point in the render loop; for example, you could change visual settings to affect the scene while a given Camera is rendering. `OnPreRender` can be a coroutine.  
  
For similar functionality that does not require the script to be on the same GameObject as a Camera component, refer to [Camera.onPreRender](Camera-onPreRender.md).  
  
**Note**: `OnPreRender` depends on the Built-in Render Pipeline and won't be called in projects using the Scriptable or Universal Render Pieplines. For similar functionality in the Scriptable Render Pipeline, refer to [RenderPipelineManager](Rendering.RenderPipelineManager.md).  
  
Unity calls `OnPreRender` after the Camera performs its culling operation. This means that if you make a change that affects what the Camera sees, the change will take effect from the next frame. To make a change to what the Camera sees in the current frame, use [MonoBehaviour.OnPreCull](MonoBehaviour.OnPreCull.md).  
  
When Unity calls `OnPreRender`, the Camera's render target and depth textures are not yet set up. If you need to access these, you can execute code later in the render loop using a [CommandBuffer](Rendering.CommandBuffer.md).

```csharp
// This script lets you enable/disable fog per camera.
// by enabling or disabling the script in the title of the Inspector
// you can turn fog on or off per camera.

using UnityEngine;
using System.Collections;

public class ExampleClass : MonoBehaviour
{
    private bool revertFogState = false;

    void OnPreRender()
    {
        revertFogState = RenderSettings.fog;
        RenderSettings.fog = enabled;
    }

    void OnPostRender()
    {
        RenderSettings.fog = revertFogState;
    }
}
```

Additional resources: [Camera.onPreRender](Camera-onPreRender.md), [MonoBehaviour.OnPreCull](MonoBehaviour.OnPreCull.md), [MonoBehaviour.OnPostRender](MonoBehaviour.OnPostRender.md), [CommandBuffer](Rendering.CommandBuffer.md), [Extending the Built-in Render Pipeline using CommandBuffers](../Manual/GraphicsCommandBuffers.md).
