---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/VFX.VisualEffectAsset.GetExposedProperties.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/VFX.VisualEffectAsset.GetExposedProperties.html"
source_sha256: 2137c5d6d358cef04ac2bc33e728622a42b372acbcd3f9ca6f2839290cc277d6
---

# [VisualEffectAsset](VFX.VisualEffectAsset.md).GetExposedProperties

## Declaration

```csharp
public void GetExposedProperties(List<VFXExposedProperty> exposedProperties);
```

### Parameters

| Parameter | Description |
| --- | --- |
| exposedProperties | The List that this function populates with exposed properties. |

### Description

Gets the name and type of every exposed property.

The returned `System.Type` is one of the following:

- [AnimationCurve](AnimationCurve.md)
- bool
- `float`
- [Gradient](Gradient.md)
- [GraphicsBuffer](GraphicsBuffer.md)
- `int`
- [Matrix4x4](Matrix4x4.md)
- [Mesh](Mesh.md)
- [SkinnedMeshRenderer](SkinnedMeshRenderer.md)
- [Texture](Texture.md)
- `uint`
- [Vector2](Vector2.md)
- [Vector3](Vector3.md)
- [Vector4](Vector4.md)

To determine the [TextureDimension](Rendering.TextureDimension.md) of a Texture, call [VisualEffectAsset.GetTextureDimension](VFX.VisualEffectAsset.GetTextureDimension.md).  
  
To determine the [VFXSpace](VFX.VFXSpace.md) of an exposed property, call [VisualEffectAsset.GetExposedSpace](VFX.VisualEffectAsset.GetExposedSpace.md).  
  
To increase the speed of the retrieval process, preallocate the `exposedProperties` input list.  
  
This example logs detailed information regarding all exposed properties:

```csharp
using System.Collections.Generic;
using UnityEngine;
using UnityEngine.Rendering;
using UnityEngine.VFX;

[ExecuteInEditMode]
class LogExposedProperties : MonoBehaviour
{
	// Called when the script or GameObject is enabled
    void OnEnable()
    {
        VisualEffect vfx = GetComponent<VisualEffect>();
        if (vfx != null && vfx.visualEffectAsset != null)
        {
            VisualEffectAsset vfxAsset = vfx.visualEffectAsset;
            var exposedProperties = new List<VFXExposedProperty>();

            // Retrieve all exposed properties from the VisualEffectAsset and store them in the list
            vfxAsset.GetExposedProperties(exposedProperties);

            if (exposedProperties.Count == 0)
            {
                Debug.Log($"There are no exposed properties for asset: {vfxAsset}");
            }

            foreach (var exposedProperty in exposedProperties)
            {
                // Retrieve additional details about the exposed property
                VFXSpace space = vfxAsset.GetExposedSpace(exposedProperty.name);
                TextureDimension texDim = vfxAsset.GetTextureDimension(exposedProperty.name);

                string log = $"{exposedProperty.name}, {exposedProperty.type}";
                if (space != VFXSpace.None)
                {
                    log += $", {space}";
                }
                if (texDim != TextureDimension.Unknown)
                {
                    log += $", {texDim}";
                }
                Debug.Log(log);
            }
        }
        else
        {
            Debug.Log("Unable to retrieve VisualEffect component or VisualEffectAsset is null.");
        }
    }
}
```
