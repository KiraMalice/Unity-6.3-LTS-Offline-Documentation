---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/OcclusionArea-size.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/OcclusionArea-size.html"
source_sha256: 5fc2fdf27ab86b82aadc92a460a28e8df94d4b126048d2b4899b1c8ae6a8765d
---

# [OcclusionArea](OcclusionArea.md).size

[Switch to Manual](../Manual/class-OcclusionArea.md "Go to OcclusionArea Component in the Manual")

## Declaration

```csharp
public Vector3 size;
```

### Description

Size that the occlusion area will have.

```csharp
using UnityEngine;

[RequireComponent(typeof(OcclusionArea))]
public class Example : MonoBehaviour
{
    // Sets an Occlusion area of 10 units in x, 20 units in y and 30 units in z
    void Start()
    {
        transform.GetComponent<OcclusionArea>().size = new Vector3(10, 20, 30);
    }
}
```
