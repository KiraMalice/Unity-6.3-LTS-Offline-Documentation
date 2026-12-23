---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ParticleSystem.EmissionModule.SetBursts.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ParticleSystem.EmissionModule.SetBursts.html"
source_sha256: 9d9d9f0361279eafe1c827dce70ccb0bbccdbe2757949842f45de69dbfb2728a
---

# [ParticleSystem.EmissionModule](ParticleSystem.EmissionModule.md).SetBursts

[Switch to Manual](../Manual/class-ParticleSystem.md "Go to ParticleSystem Component in the Manual")

## Declaration

```csharp
public void SetBursts(Burst[] bursts);
```

## Declaration

```csharp
public void SetBursts(Burst[] bursts,
int size);
```

### Parameters

| Parameter | Description |
| --- | --- |
| bursts | Array of bursts. |
| size | Optional array size for if the burst count is less than the array size. |

### Description

Sets the burst array.

Additional resources: [Burst](ParticleSystem.Burst.md), ParticleSystem.GetBursts.

```csharp
using UnityEngine;
using System.Collections;

[RequireComponent(typeof(ParticleSystem))]
public class ExampleClass : MonoBehaviour
{
    private ParticleSystem ps;

    void Start()
    {
        ps = GetComponent<ParticleSystem>();

        var emission = ps.emission;
        emission.enabled = true;
        emission.SetBursts(new ParticleSystem.Burst[] { new ParticleSystem.Burst(0.0f, 100, 200), new ParticleSystem.Burst(1.0f, 10, 20) });
    }
}
```
