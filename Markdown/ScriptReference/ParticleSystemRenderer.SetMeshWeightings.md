---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ParticleSystemRenderer.SetMeshWeightings.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ParticleSystemRenderer.SetMeshWeightings.html"
source_sha256: e79efea12b8076feeadc66a5fbebcf2eda064fc2ef040ae72d2dbb9b0505b0e2
---

# [ParticleSystemRenderer](ParticleSystemRenderer.md).SetMeshWeightings

## Declaration

```csharp
public void SetMeshWeightings(float[] weightings,
int size);
```

## Declaration

```csharp
public void SetMeshWeightings(float[] weightings);
```

### Parameters

| Parameter | Description |
| --- | --- |
| weightings | The array of weights to use. |
| size | The number of elements from the weighting array to apply. |

### Description

Sets the weights that the [ParticleSystemRenderer](ParticleSystemRenderer.md) uses to assign Meshes to particles.

The [ParticleSystemRenderer](ParticleSystemRenderer.md) only uses these weights if you set [ParticleSystemRenderer.renderMode](ParticleSystemRenderer-renderMode.md) to [ParticleSystemRenderMode.Mesh](ParticleSystemRenderMode.Mesh.md) and set [ParticleSystemRenderer.meshDistribution](ParticleSystemRenderer-meshDistribution.md) to [ParticleSystemMeshDistribution.NonUniformRandom](ParticleSystemMeshDistribution.NonUniformRandom.md).

The weightings are relative to each other but can be any positive value. For example, if you set the weights to 6 and 3, the ParticleSystemRenderer randomly selects the first Mesh approximately twice as often as the second Mesh. It can be most intuitive to use percentages for the weightings and ensure that the sum of the weightings adds up to 100, but this is not a requirement.

```csharp
using UnityEngine;
using System.Collections;

[RequireComponent(typeof(ParticleSystem))]
public class ExampleClass : MonoBehaviour
{
    private ParticleSystem ps;
    private ParticleSystemRenderer psr;

    void Start() {

        ps = GetComponent<ParticleSystem>();
        psr = GetComponent<ParticleSystemRenderer>();

        psr.renderMode = ParticleSystemRenderMode.Mesh;
        psr.meshDistribution = ParticleSystemMeshDistribution.NonUniformRandom;
        psr.SetMeshes(new Mesh[]{ Resources.GetBuiltinResource<Mesh>("Capsule.fbx"), Resources.GetBuiltinResource<Mesh>("Cube.fbx"), Resources.GetBuiltinResource<Mesh>("Sphere.fbx") });
        psr.SetMeshWeightings(new float[]{ 0.1f, 0.1f, 0.8f });
    }

    void OnGUI() {
        GUI.Label(new Rect(25, 40, 200, 30), "Mesh Count: " + psr.meshCount.ToString());
    }
}
```
