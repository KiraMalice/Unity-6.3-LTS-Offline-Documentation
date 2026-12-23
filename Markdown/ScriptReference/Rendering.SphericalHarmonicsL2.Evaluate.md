---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.SphericalHarmonicsL2.Evaluate.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.SphericalHarmonicsL2.Evaluate.html"
source_sha256: e64b791ea4f720bbb9e9b26dc6dc556836d1a21b4c9d96115fa024fd5837401f
---

# [SphericalHarmonicsL2](Rendering.SphericalHarmonicsL2.md).Evaluate

## Declaration

```csharp
public void Evaluate(Vector3[] directions,
Color[] results);
```

### Parameters

| Parameter | Description |
| --- | --- |
| directions | Array of normalized directions in which to evaluate the spherical harmonics. |
| results | Output array for the evaluated values. The order of the results is the same as the directions array. |

### Description

Evaluates the spherical harmonics for each given direction. The `directions` and `results` arrays must have the same size.

```csharp
using System.Collections;
using UnityEngine;

public class ExampleClass : MonoBehaviour
{
    void Start()
    {
        UnityEngine.Rendering.SphericalHarmonicsL2 sh2;
        LightProbes.GetInterpolatedProbe(new Vector3(0.0f, 0.0f, 0.0f), null, out sh2);

        Vector3[] directions = new Vector3[]
        {
            new Vector3(0.0f, 1.0f, 0.0f),
            new Vector3(0.0f, -1.0f, 0.0f)
        };
        Color[] results = new Color[2];

        sh2.Evaluate(directions, results);
    }
}
```
