---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Light-layerShadowCullDistances.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Light-layerShadowCullDistances.html"
source_sha256: 97dde898c593effe65831a86f1deb2b5eb35055dfe681dfa541715f08c4d001e
---

# [Light](Light.md).layerShadowCullDistances

[Switch to Manual](../Manual/class-Light.md "Go to Light Component in the Manual")

## Declaration

```csharp
public float[] layerShadowCullDistances;
```

### Description

Per-light, per-layer shadow culling distances. Directional lights only.

Dynamic shadows can be cast into view from shadow casters that are very far away from the camera. At low incident light angles, this can lead to a lot of objects needing to cast dynamic shadows, which in turn can result in high rendering costs during shadow maps generation.  
  
Using [Light.layerShadowCullDistances](Light-layerShadowCullDistances.md) lets you limit, on a per-layer basis, how far from the camera shadows casters are allowed to be before they get culled from shadow maps generation. The feature complements [Camera.layerCullDistances](Camera-layerCullDistances.md), but only affects shadow casting, not regular object rendering.  
  
Just like [Camera.layerCullDistances](Camera-layerCullDistances.md), [Light.layerShadowCullDistances](Light-layerShadowCullDistances.md) requires that you assign a float array of exactly 32 values. A distance of 0 in a layer's index means keep current behaviour for that layer. Assigning null completely disables shadow distance culling, and is effectively the same as passing an array of 32 zeros.  
  
By default, per-layer shadow culling will use a plane aligned with the camera. You can change this to a sphere by setting [Camera.layerCullSpherical](Camera-layerCullSpherical.md) to true. The effect of this flag is shared by both [Camera.layerCullDistances](Camera-layerCullDistances.md) and [Light.layerShadowCullDistances](Light-layerShadowCullDistances.md).  
  
Please be aware that when you restrict camera culling distances using [Camera.layerCullDistances](Camera-layerCullDistances.md), this also restricts shadow casting to those same culling distances. As a result, if you use [Camera.layerCullDistances](Camera-layerCullDistances.md) and [Light.layerShadowCullDistances](Light-layerShadowCullDistances.md) at the same time \*for the same layer index\*, the effective shadow culling distance for that layer will be the smallest of those two distances. For layer indices where one of the values are zero, the other value gets used directly, and for layer indices where both values are zero, no special culling behaviour gets applied for that layer.  
  
Only works with [LightType.Directional](LightType.Directional.md) lights.  
  
See Also: [Camera.layerCullDistances](Camera-layerCullDistances.md), [Camera.layerCullSpherical](Camera-layerCullSpherical.md)

```csharp
using UnityEngine;

[RequireComponent(typeof(Light))]
public class LayerShadowCullDistancesExample : MonoBehaviour
{
    void OnEnable()
    {
        // Setup shadow cull distances
        var shadowCullDistances = new float[32];
        shadowCullDistances[10] = 5f;   // Let's imagine this is our 'Tiny Objects' layer
        shadowCullDistances[11] = 15f;  // Let's imagine this is our 'Small Things' layer
        shadowCullDistances[12] = 100f; // Let's imagine this is our 'Trees' layer

        // Assign shadow cull distances. This will only affect layers 10, 11 and 12.
        GetComponent<Light>().layerShadowCullDistances = shadowCullDistances;
    }

    void OnDisable()
    {
        // Completely disable shadow cull distances
        GetComponent<Light>().layerShadowCullDistances = null;
    }
}
```
