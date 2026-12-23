---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ReflectionProbe.IsFinishedRendering.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ReflectionProbe.IsFinishedRendering.html"
source_sha256: b8d4451903e5e1b1f25b21db31f5f76c075f5ad88d098905a073263acba60ad1
---

# [ReflectionProbe](ReflectionProbe.md).IsFinishedRendering

[Switch to Manual](../Manual/class-ReflectionProbe.md "Go to ReflectionProbe Component in the Manual")

## Declaration

```csharp
public bool IsFinishedRendering(int renderId);
```

### Parameters

| Parameter | Description |
| --- | --- |
| renderId | An integer representing the RenderID as returned by the RenderProbe method. |

### Returns

**bool**
True if the render has finished, false otherwise.  
  
 Additional resources: [timeSlicingMode](ReflectionProbe-timeSlicingMode.md)

### Description

Checks if a probe has finished a time-sliced render.

```csharp
using UnityEngine;
using System.Collections;


public class UpdateProbeEvery2Seconds : MonoBehaviour
{
    private int RenderId = -1;
    private ReflectionProbe TheProbe;
    public RenderTexture TargetTexture;

    IEnumerator Start()
    {
        TheProbe = GetComponent<ReflectionProbe>();

        // set the probe to render in time-slicing mode and make sure all faces of the cubemap render the same frame.
        TheProbe.timeSlicingMode = UnityEngine.Rendering.ReflectionProbeTimeSlicingMode.AllFacesAtOnce;
        while (true)
        {
            yield return new WaitForSeconds(2.0f);

            // render the probe over several frames and blit into TargetTexture once finished.
            RenderId = TheProbe.RenderProbe(TargetTexture);
        }
    }

    void Update()
    {
        if (TheProbe.IsFinishedRendering(RenderId))
        {
            // Probe has finished rendering, do something with the render texture
        }
    }
}
```
