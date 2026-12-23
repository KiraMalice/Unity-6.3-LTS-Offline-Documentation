---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Camera-layerCullDistances.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Camera-layerCullDistances.html"
source_sha256: cd7854d29731d1fa828c4006f3042595c0e43135dfa00b1b9c92e9f38d8d1b48
---

# [Camera](Camera.md).layerCullDistances

[Switch to Manual](../Manual/class-Camera.md "Go to Camera Component in the Manual")

## Declaration

```csharp
public float[] layerCullDistances;
```

### Description

Per-layer culling distances.

Normally Camera skips rendering of objects that are further away than [farClipPlane](Camera-farClipPlane.md).
You can set up some [Layers](../Manual/Layers.md) to use smaller culling distances using layerCullDistances.
This is very useful to cull small objects early on, if you put them into appropriate layers.  
  
When assigning layerCullDistances, you need to assign float array that has 32 values.
Zero values in cull distances means "use far plane distance".  
  
By default, per-layer culling will use a plane aligned with the camera. You can change this to
a sphere by setting layerCullSpherical on the Camera to true.

```csharp
using UnityEngine;
using System.Collections;

public class ExampleClass : MonoBehaviour
{
    void Start()
    {
        Camera camera = GetComponent<Camera>();
        float[] distances = new float[32];
        distances[10] = 15;
        camera.layerCullDistances = distances;
    }
}
```

Additional resources: [farClipPlane](Camera-farClipPlane.md), [layerCullSpherical](Camera-layerCullSpherical.md).
