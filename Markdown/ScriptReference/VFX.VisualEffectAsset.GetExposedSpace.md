---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/VFX.VisualEffectAsset.GetExposedSpace.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/VFX.VisualEffectAsset.GetExposedSpace.html"
source_sha256: 73b6c9a3a30d897a700f9227e3724658ac7649c99ecd4f9fbc4a7cb80ffa5e16
---

# [VisualEffectAsset](VFX.VisualEffectAsset.md).GetExposedSpace

## Declaration

```csharp
public VFX.VFXSpace GetExposedSpace(int nameID);
```

## Declaration

```csharp
public VFX.VFXSpace GetExposedSpace(string name);
```

### Parameters

| Parameter | Description |
| --- | --- |
| nameID | The ID of the property. This is the same ID that [Shader.PropertyToID](Shader.PropertyToID.md) returns. |
| name | The name of the property. |

### Returns

**VFXSpace**
The expected space of the property.

### Description

Provides the configured space of an exposed property in VisualEffectAsset.

VFXSpace.None will be returned if the property doesn't exist or isn't spaceable.  
  
The [VisualEffect.SetVector3](VFX.VisualEffect.SetVector3.md) won't apply any automatic transform, because `VisualEffect` expects raw values.  
  
Additional resources: [VisualEffectAsset.GetExposedProperties](VFX.VisualEffectAsset.GetExposedProperties.md), [VisualEffectAsset.GetExposedSpace](VFX.VisualEffectAsset.GetExposedSpace.md), [VisualEffectAsset.GetTextureDimension](VFX.VisualEffectAsset.GetTextureDimension.md).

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

This example logs detailed information regarding all exposed properties.
