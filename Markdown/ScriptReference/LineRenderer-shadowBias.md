---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LineRenderer-shadowBias.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LineRenderer-shadowBias.html"
source_sha256: 791ef5578396f10176f7a704dafb18133245c7f81594cebccab727e84f1b73cf
---

# [LineRenderer](LineRenderer.md).shadowBias

[Switch to Manual](../Manual/class-LineRenderer.md "Go to LineRenderer Component in the Manual")

## Declaration

```csharp
public float shadowBias;
```

### Description

Apply a shadow bias to prevent self-shadowing artifacts. The specified value is the proportion of the line width at each segment.

```csharp
using UnityEngine;
using System.Collections;

[RequireComponent(typeof(LineRenderer))]
public class ExampleClass : MonoBehaviour
{
    private LineRenderer lr;

    void Start()
    {
        lr = GetComponent<LineRenderer>();
        lr.material = new Material(Shader.Find("Standard"));
        lr.castShadows = true;
        lr.receiveShadows = true;
        lr.shadowBias = 0.3f;

        // Set some positions
        Vector3[] positions = new Vector3[3];
        positions[0] = new Vector3(-2.0f, -2.0f, 0.0f);
        positions[1] = new Vector3(0.0f, 2.0f, 0.0f);
        positions[2] = new Vector3(2.0f, -2.0f, 0.0f);
        lr.positionCount = positions.Length;
        lr.SetPositions(positions);
    }
}
```
