---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LineRenderer-useWorldSpace.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LineRenderer-useWorldSpace.html"
source_sha256: 6615229e54be9a907a91e8e001b94c4422bfe0b8bad79c98dc25062c5d818d2e
---

# [LineRenderer](LineRenderer.md).useWorldSpace

[Switch to Manual](../Manual/class-LineRenderer.md "Go to LineRenderer Component in the Manual")

## Declaration

```csharp
public bool useWorldSpace;
```

### Description

If enabled, the lines are defined in world space.

This means the object's position is ignored, and the lines are rendered around world origin.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    // Creates a line renderer at the origin with 2 colors.

    void Start()
    {
        LineRenderer lineRenderer;
        lineRenderer = gameObject.AddComponent<LineRenderer>();
        lineRenderer.useWorldSpace = false;
        lineRenderer.material = new Material(Shader.Find("Sprites/Default"));
        lineRenderer.SetColors(Color.red, Color.yellow);
    }
}
```
