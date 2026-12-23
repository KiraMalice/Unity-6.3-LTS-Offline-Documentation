---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/OcclusionArea-center.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/OcclusionArea-center.html"
source_sha256: 201f99ffe4cb451ca9d132bb5fa34b7285c93c3c8e1ca6bcac7f61462fbe7b78
---

# [OcclusionArea](OcclusionArea.md).center

[Switch to Manual](../Manual/class-OcclusionArea.md "Go to OcclusionArea Component in the Manual")

## Declaration

```csharp
public Vector3 center;
```

### Description

Center of the occlusion area relative to the transform.

```csharp
using UnityEngine;

[RequireComponent(typeof(OcclusionArea))]
public class Example : MonoBehaviour
{
    // Sets the center of the occlusion area to the center of the transform
    void Start()
    {
        transform.GetComponent<OcclusionArea>().center = Vector3.zero;
    }
}
```
