---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/VFX.VFXExposedProperty.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/VFX.VFXExposedProperty.html"
source_sha256: 2e54dbe2c9ada8878923ff41170208b74ea2440016af2581fcaeee6f974951da
---

# VFXExposedProperty

struct in
UnityEngine.VFX

## Declaration

```csharp

```

### Description

This structure describes an exposed property on a [VisualEffectAsset](VFX.VisualEffectAsset.md).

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

### Properties

| Property | Description |
| --- | --- |
| [name](VFX.VFXExposedProperty-name.md) | The name of the exposed property. |
| [type](VFX.VFXExposedProperty-type.md) | The type of the exposed property. |
