---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ParticleSystem.EmissionModule.GetBursts.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ParticleSystem.EmissionModule.GetBursts.html"
source_sha256: 96c31e3ff575652fe5595a99f38d53cb2be6249d6da3cd4797153c72b69a0289
---

# [ParticleSystem.EmissionModule](ParticleSystem.EmissionModule.md).GetBursts

[Switch to Manual](../Manual/class-ParticleSystem.md "Go to ParticleSystem Component in the Manual")

## Declaration

```csharp
public int GetBursts(Burst[] bursts);
```

### Parameters

| Parameter | Description |
| --- | --- |
| bursts | Array of bursts to fill. |

### Returns

**int**
The number of bursts in the array.

### Description

Gets the burst array.

Additional resources: [Burst](ParticleSystem.Burst.md), ParticleSystem.SetBursts.

```csharp
using UnityEngine;
using System.Collections;

[RequireComponent(typeof(ParticleSystem))]
public class ExampleClass : MonoBehaviour
{
    private ParticleSystem ps;
    public float hSliderValue = 5.0f;

    void Start()
    {
        ps = GetComponent<ParticleSystem>();

        var emission = ps.emission;
        emission.enabled = true;
        emission.SetBursts(new ParticleSystem.Burst[] { new ParticleSystem.Burst(0.0f, 100) });
    }

    void Update()
    {
        var emission = ps.emission;
        ParticleSystem.Burst[] bursts = new ParticleSystem.Burst[emission.burstCount];
        emission.GetBursts(bursts);

        var main = ps.main;
        bursts[0].minCount = bursts[0].maxCount = (short)hSliderValue;

        emission.SetBursts(bursts);
    }

    void OnGUI()
    {
        hSliderValue = GUI.HorizontalSlider(new Rect(25, 45, 100, 30), hSliderValue, 5.0f, 200.0f);
    }
}
```
