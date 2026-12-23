---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/VFX.VisualEffectAsset.GetTextureDimension.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/VFX.VisualEffectAsset.GetTextureDimension.html"
source_sha256: b37616017ef91f6cadaf981212e27d0d5d8fd899114e1e5590e2b569fd38ccfe
---

# [VisualEffectAsset](VFX.VisualEffectAsset.md).GetTextureDimension

## Declaration

```csharp
public Rendering.TextureDimension GetTextureDimension(int nameID);
```

## Declaration

```csharp
public Rendering.TextureDimension GetTextureDimension(string name);
```

### Parameters

| Parameter | Description |
| --- | --- |
| nameID | The ID of the property. This is the same ID that [Shader.PropertyToID](Shader.PropertyToID.md) returns. |
| name | The name of the property. |

### Description

Gets the [TextureDimension](Rendering.TextureDimension.md) of a named exposed Texture.

Additional resources: [VisualEffectAsset.GetExposedProperties](VFX.VisualEffectAsset.GetExposedProperties.md), [VisualEffectAsset.GetExposedSpace](VFX.VisualEffectAsset.GetExposedSpace.md), [VisualEffectAsset.GetTextureDimension](VFX.VisualEffectAsset.GetTextureDimension.md).  
  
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
