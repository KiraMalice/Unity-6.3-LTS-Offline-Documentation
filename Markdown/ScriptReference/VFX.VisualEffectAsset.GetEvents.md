---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/VFX.VisualEffectAsset.GetEvents.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/VFX.VisualEffectAsset.GetEvents.html"
source_sha256: bd21d5cf2c7c6226ae53237032bfac10096ef6eb7e34af1f8ee1949dcac278f5
---

# [VisualEffectAsset](VFX.VisualEffectAsset.md).GetEvents

## Declaration

```csharp
public void GetEvents(List<string> names);
```

### Parameters

| Parameter | Description |
| --- | --- |
| names | The List that this function populates with the event system names. |

### Description

Gets the name of every Event connected to a system.

To increase the speed of the retrieval process, preallocate the `names` input list.  
  
Additional resources: [VisualEffect.SendEvent](VFX.VisualEffect.SendEvent.md).

```csharp
using System.Collections.Generic;
using UnityEngine;
using UnityEngine.VFX;

[ExecuteInEditMode]
class LogEventNames : MonoBehaviour
{
	// Called when the script or GameObject is enabled
    void OnEnable()
    {
        VisualEffect vfx = GetComponent<VisualEffect>();
        if (vfx != null && vfx.visualEffectAsset != null)
        {
            VisualEffectAsset vfxAsset = vfx.visualEffectAsset;
            var eventNames = new List<string>();

            // Retrieve all events from the VisualEffectAsset and store them in the list
            vfxAsset.GetEvents(eventNames);
            if (eventNames.Count == 0)
            {
                Debug.Log($"There are no events listed for asset: {vfxAsset}");
            }

            foreach (var eventName in eventNames)
            {
                Debug.Log($"Event: {eventName}");
            }
        }
        else
        {
            Debug.Log("Unable to retrieve VisualEffect component or VisualEffectAsset is null.");
        }
    }
}
```

This example logs all available events in the attached `VisualEffectAsset`.
