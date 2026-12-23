---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Camera-onPreCull.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Camera-onPreCull.html"
source_sha256: 44a15e3d731788bf2ca97b5786285d19a8f7a71dfec87ce3f2db1d87b9b283fc
---

# [Camera](Camera.md).onPreCull

[Switch to Manual](../Manual/class-Camera.md "Go to Camera Component in the Manual")

## Declaration

```csharp
public static Camera.CameraCallback onPreCull;
```

### Description

Delegate that you can use to execute custom code before a [Camera](Camera.md) culls the scene.

In the Built-in Render Pipeline, Unity calls `onPreCull` before performing the culling operation that determines what a Camera can see. To execute custom code at this point, create callbacks that match the signature of [CameraCallback](Camera.CameraCallback.md), and add them to this delegate. For example, you could change a Camera's settings to affect what the Camera sees.  
  
For similar functionality that applies only to a single Camera and requires your script to be on the same GameObject, see [MonoBehaviour.OnPreCull](MonoBehaviour.OnPreCull.md).  
  
If you're using a Scriptable Render Pipeline, for example the Universal Render Pipeline, use [RenderPipelineManager](Rendering.RenderPipelineManager.md) instead.

```csharp
using UnityEngine;

public class CameraCallbackExample : MonoBehaviour
{
    // Add your callback to the delegate's invocation list
    void Start()
    {
        Camera.onPreCull += OnPreCullCallback;
    }

    // Unity calls the methods in this delegate's invocation list before rendering any camera
    void OnPreCullCallback(Camera cam)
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
        Camera.onPreCull -= OnPreCullCallback;
    }
}
```

Additional resources: [CameraCallback](Camera.CameraCallback.md), [Camera.onPreRender](Camera-onPreRender.md), [Camera.onPostRender](Camera-onPostRender.md), [MonoBehaviour.OnPreCull](MonoBehaviour.OnPreCull.md), [CommandBuffer](Rendering.CommandBuffer.md), [Extending the Built-in Render Pipeline using CommandBuffers](../Manual/GraphicsCommandBuffers.md).
