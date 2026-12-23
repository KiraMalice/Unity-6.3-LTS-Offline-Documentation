---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ParticleSystem-customData.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ParticleSystem-customData.html"
source_sha256: a36369965cf44096c59385ecde817644d6af172aca9a4efe7615698532c5262d
---

# [ParticleSystem](ParticleSystem.md).customData

[Switch to Manual](../Manual/class-ParticleSystem.md "Go to ParticleSystem Component in the Manual")

## Declaration

```csharp
public ParticleSystem.CustomDataModule customData;
```

### Description

Script interface for the CustomDataModule of a Particle System.

Once configured, this module will generate custom per-particle data, which you can use either in script or shaders.
To read the data from script, simply call [ParticleSystem.GetCustomParticleData](ParticleSystem.GetCustomParticleData.md).
To read it in a shader, enable the custom data streams in the [ParticleSystemRenderer](ParticleSystemRenderer.md) Module, or call [ParticleSystemRenderer.SetActiveVertexStreams](ParticleSystemRenderer.SetActiveVertexStreams.md) from script. Once enabled, the custom data will be passed to your vertex shader through a TEXCOORD channel. The [ParticleSystemRenderer](ParticleSystemRenderer.md) Inspector will tell you which channels are being used.  
  
Particle System modules do not need to be reassigned back to the system; they are interfaces and not independent objects.  
  
Additional resources: [ParticleSystemRenderer.SetActiveVertexStreams](ParticleSystemRenderer.SetActiveVertexStreams.md).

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

        customData.SetMode(ParticleSystemCustomData.Custom1, UnityEngine.ParticleSystemCustomDataMode.Color);
        customData.SetColor(ParticleSystemCustomData.Custom1, grad);
    }
}
```
