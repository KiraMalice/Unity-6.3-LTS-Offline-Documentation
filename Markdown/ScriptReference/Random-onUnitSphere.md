---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Random-onUnitSphere.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Random-onUnitSphere.html"
source_sha256: d6d596c5853b639de5c206dfdedb98235a69ac038481eb3c68b56630e7fd3985
---

# [Random](Random.md).onUnitSphere

[Switch to Manual](../Manual/class-Random.md "Go to Random Component in the Manual")

## Declaration

```csharp
public static Vector3 onUnitSphere;
```

### Description

Returns a random point on the surface of a sphere with radius 1.0 (Read Only).

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void Start()
    {
        // Sets the rigidbody velocity to 10 and in a random direction.

        GetComponent<Rigidbody>().velocity = Random.onUnitSphere * 10;
    }
}
```
