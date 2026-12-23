---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ParticleSystem.EmissionModule-burstCount.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ParticleSystem.EmissionModule-burstCount.html"
source_sha256: 54bb9f9dfb1f6a532d654f194c9188459e2a0474a49c38eacef0eec5ca52bb5f
---

# [ParticleSystem.EmissionModule](ParticleSystem.EmissionModule.md).burstCount

[Switch to Manual](../Manual/class-ParticleSystem.md "Go to ParticleSystem Component in the Manual")

## Declaration

```csharp
public int burstCount;
```

### Description

The current number of bursts.

Additional resources: [Burst](ParticleSystem.Burst.md), ParticleSystem.GetBursts, ParticleSystem.SetBursts.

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
