---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LineRenderer-alignment.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LineRenderer-alignment.html"
source_sha256: 5270ce7349e1c4d78e900617f325a1c4c0c42d61edd766f18b64bb06d4346c2a
---

# [LineRenderer](LineRenderer.md).alignment

[Switch to Manual](../Manual/class-LineRenderer.md "Go to LineRenderer Component in the Manual")

## Declaration

```csharp
public LineAlignment alignment;
```

### Description

Select whether the line will face the camera, or the orientation of the Transform Component.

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
        lr.material = new Material(Shader.Find("Sprites/Default"));

        // Set some positions
        Vector3[] positions = new Vector3[3];
        positions[0] = new Vector3(-2.0f, -2.0f, 0.0f);
        positions[1] = new Vector3(0.0f, 2.0f, 0.0f);
        positions[2] = new Vector3(2.0f, -2.0f, 0.0f);
        lr.positionCount = positions.Length;
        lr.SetPositions(positions);

        // Set to face its Transform Component
        lr.alignment = LineAlignment.TransformZ;
    }
}
```
