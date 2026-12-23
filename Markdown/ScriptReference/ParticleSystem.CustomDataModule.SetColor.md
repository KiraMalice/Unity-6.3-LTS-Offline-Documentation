---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ParticleSystem.CustomDataModule.SetColor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ParticleSystem.CustomDataModule.SetColor.html"
source_sha256: 8b464e309580107ddf0075a81312f8c259a9e5efd7d492c122ac6c709a771a9f
---

# [ParticleSystem.CustomDataModule](ParticleSystem.CustomDataModule.md).SetColor

[Switch to Manual](../Manual/class-ParticleSystem.md "Go to ParticleSystem Component in the Manual")

## Declaration

```csharp
public void SetColor(ParticleSystemCustomData stream,
ParticleSystem.MinMaxGradient gradient);
```

### Parameters

| Parameter | Description |
| --- | --- |
| stream | The name of the custom data stream to apply the gradient to. |
| gradient | The gradient to be used for generating custom color data. |

### Description

Set a [MinMaxGradient](ParticleSystem.MinMaxGradient.md), in order to generate custom HDR color data.

Additional resources: [ParticleSystem.CustomDataModule.GetColor](ParticleSystem.CustomDataModule.GetColor.md), [ParticleSystem.GetCustomParticleData](ParticleSystem.GetCustomParticleData.md).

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

        Gradient grad = new Gradient();
        grad.SetKeys(new GradientColorKey[] { new GradientColorKey(Color.blue, 0.0f), new GradientColorKey(Color.red, 1.0f) }, new GradientAlphaKey[] { new GradientAlphaKey(1.0f, 0.0f), new GradientAlphaKey(0.0f, 1.0f) });

        customData.SetMode(ParticleSystemCustomData.Custom1, ParticleSystemCustomDataMode.Color);
        customData.SetColor(ParticleSystemCustomData.Custom1, grad);
    }
}
```
