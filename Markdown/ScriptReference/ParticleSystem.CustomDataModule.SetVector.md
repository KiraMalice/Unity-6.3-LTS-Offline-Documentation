---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ParticleSystem.CustomDataModule.SetVector.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ParticleSystem.CustomDataModule.SetVector.html"
source_sha256: 2563e6b8f4f5e75209a674f15226824699834f7d410a753b123a3bac961ac61e
---

# [ParticleSystem.CustomDataModule](ParticleSystem.CustomDataModule.md).SetVector

[Switch to Manual](../Manual/class-ParticleSystem.md "Go to ParticleSystem Component in the Manual")

## Declaration

```csharp
public void SetVector(ParticleSystemCustomData stream,
int component,
ParticleSystem.MinMaxCurve curve);
```

### Parameters

| Parameter | Description |
| --- | --- |
| stream | The name of the custom data stream to apply the curve to. |
| component | The component index to apply the curve to (0-3, mapping to the xyzw components of a Vector4 or float4). |
| curve | The curve to be used for generating custom data. |

### Description

Set a [MinMaxCurve](ParticleSystem.MinMaxCurve.md), in order to generate custom data.

Additional resources: [ParticleSystem.CustomDataModule.GetVector](ParticleSystem.CustomDataModule.GetVector.md), [ParticleSystem.GetCustomParticleData](ParticleSystem.GetCustomParticleData.md).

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
