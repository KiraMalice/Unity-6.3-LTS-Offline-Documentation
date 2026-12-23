---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Camera-onPostRender.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Camera-onPostRender.html"
source_sha256: 912b8e8b03c0c801d1417b4344bf5909e2635694ba727d9ef39571b2211c092d
---

# [Camera](Camera.md).onPostRender

[Switch to Manual](../Manual/class-Camera.md "Go to Camera Component in the Manual")

## Declaration

```csharp
public static Camera.CameraCallback onPostRender;
```

### Description

Delegate that you can use to execute custom code after a [Camera](Camera.md) renders the scene.

In the Built-in Render Pipeline, Unity calls `onPostRender` after any Camera finishes rendering. To execute custom code at this point, create callbacks that match the signature of [CameraCallback](Camera.CameraCallback.md), and add them to this delegate.  
  
For similar functionality that applies only to a single Camera and requires your script to be on the same GameObject, see [MonoBehaviour.OnPostRender](MonoBehaviour.OnPostRender.md).  
  
If you're using a Scriptable Render Pipeline, for example the Universal Render Pipeline, use [RenderPipelineManager](Rendering.RenderPipelineManager.md) instead.  
  
To execute code after Unity renders all Cameras and GUI, use [WaitForEndOfFrame](WaitForEndOfFrame.md) or a [CommandBuffer](Rendering.CommandBuffer.md).

```csharp
using UnityEngine;

public class CameraCallbackExample : MonoBehaviour
{
    // Add your callback to the delegate's invocation list
    void Start()
    {
        Camera.onPostRender += OnPostRenderCallback;
    }

    // Unity calls the methods in this delegate's invocation list before rendering any camera
    void OnPostRenderCallback(Camera cam)
    {
        Debug.Log("Camera callback: Camera name is " + cam.name);

        // Unity calls this for every active Camera.
        // If you're only interested in a particular Camera,
        // check whether the Camera is the one you're interested in
        if (cam == Camera.main)
        {
            // Put your custom code here
        }
    }

    // Remove your callback from the delegate's invocation list
    void OnDestroy()
    {
        Camera.onPostRender -= OnPostRenderCallback;
    }
}
```

Additional resources: [CameraCallback](Camera.CameraCallback.md), [Camera.onPreRender](Camera-onPreRender.md), [Camera.onPreCull](Camera-onPreCull.md), [MonoBehaviour.OnPostRender](MonoBehaviour.OnPostRender.md), [CommandBuffer](Rendering.CommandBuffer.md), [Extending the Built-in Render Pipeline using CommandBuffers](../Manual/GraphicsCommandBuffers.md), [WaitForEndOfFrame](WaitForEndOfFrame.md).
