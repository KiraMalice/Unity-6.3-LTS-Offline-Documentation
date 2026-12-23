---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ParticleSystem.CustomDataModule.SetVectorComponentCount.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ParticleSystem.CustomDataModule.SetVectorComponentCount.html"
source_sha256: 7f1c11151d5fc49f1aa8685caa83e898003d9e2a8f539dee3106055d95039009
---

# [ParticleSystem.CustomDataModule](ParticleSystem.CustomDataModule.md).SetVectorComponentCount

[Switch to Manual](../Manual/class-ParticleSystem.md "Go to ParticleSystem Component in the Manual")

## Declaration

```csharp
public void SetVectorComponentCount(ParticleSystemCustomData stream,
int count);
```

### Parameters

| Parameter | Description |
| --- | --- |
| stream | The name of the custom data stream to apply the curve to. |
| curveCount | The number of curves to generate data for. |

### Description

Specify how many curves are used to generate custom data for this stream.

Additional resources: [ParticleSystem.CustomDataModule.GetVectorComponentCount](ParticleSystem.CustomDataModule.GetVectorComponentCount.md), [MinMaxCurve](ParticleSystem.MinMaxCurve.md), [ParticleSystem.GetCustomParticleData](ParticleSystem.GetCustomParticleData.md).

```csharp
using UnityEngine;
using System.Collections;

[RequireComponent(typeof(ParticleSystem))]
public class ExampleClass : MonoBehaviour
{
    void Start()
    {
        ParticleSystem ps = GetComponent<ParticleSystem>();
        var customData = ps.customData;
        customData.enabled = true;

        AnimationCurve curve = new AnimationCurve();
        curve.AddKey(0.0f, 0.0f);
        curve.AddKey(1.0f, 1.0f);

        customData.SetMode(ParticleSystemCustomData.Custom1, ParticleSystemCustomDataMode.Vector);
        customData.SetVectorComponentCount(ParticleSystemCustomData.Custom1, 1);
        customData.SetVector(ParticleSystemCustomData.Custom1, 0, new ParticleSystem.MinMaxCurve(1.0f, curve));
    }
}
```
