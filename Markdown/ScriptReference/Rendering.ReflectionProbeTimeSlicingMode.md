---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.ReflectionProbeTimeSlicingMode.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.ReflectionProbeTimeSlicingMode.html"
source_sha256: 559b2e06c80d6fb07d1fdfb514fbe6468975c83f6ca188a0f1a034de22b2a368
---

# ReflectionProbeTimeSlicingMode

enumeration

## Declaration

```csharp

```

### Description

Options for distributing the update workload of a reflection probe, if [ReflectionProbe.mode](ReflectionProbe-mode.md) is set to [ReflectionProbeMode.Realtime](Rendering.ReflectionProbeMode.Realtime.md) and [ReflectionProbe.refreshMode](ReflectionProbe-refreshMode.md) is set to [ReflectionProbeRefreshMode.EveryFrame](Rendering.ReflectionProbeRefreshMode.EveryFrame.md).

Unity updates the cubemap of a reflection probe by rendering the entire scene onto each of its faces, then generates mipmaps of each face using specialized filtering for glossy reflection. This process is performance-intensive, but you can use `ReflectionProbeTimeSlicingMode` to adjust the impact on the framerate.

```csharp
using UnityEngine;
using UnityEngine.Rendering;

public class ReflectionProbeTimeSlicingModeExample : MonoBehaviour
{
    public ReflectionProbe reflectionProbe;

    void Start()
    {
        if (reflectionProbe == null)
        {
            // Add a GameObject with a ReflectionProbe component
            GameObject probeGameObject = new GameObject("Realtime Reflection Probe");
            reflectionProbe = probeGameObject.AddComponent<ReflectionProbe>();

			// Set the modes so that the probe is updated every frame.
            reflectionProbe.mode = ReflectionProbeMode.Realtime;
            reflectionProbe.refreshMode = ReflectionProbeRefreshMode.EveryFrame;

            // Set the mode to do time-sliced updates
            reflectionProbe.timeSlicingMode = ReflectionProbeTimeSlicingMode.IndividualFaces;
        }
    }
}
```

### Properties

| Property | Description |
| --- | --- |
| [AllFacesAtOnce](Rendering.ReflectionProbeTimeSlicingMode.AllFacesAtOnce.md) | Spreads the cubemap update over 9 frames, so that all faces are rendered in the first frame. Generates mipmaps over the subsequent 8 frames. |
| [IndividualFaces](Rendering.ReflectionProbeTimeSlicingMode.IndividualFaces.md) | Spreads the cubemap update over 14 frames, so that each face is rendered per frame. Generates mipmaps over the subsequent 8 frames. This option significantly reduces the impact on the framerate, but may lead to inconsistent results, particularly during dynamic lighting changes. |
| [NoTimeSlicing](Rendering.ReflectionProbeTimeSlicingMode.NoTimeSlicing.md) | Updates the entire cubemap in one frame. |
