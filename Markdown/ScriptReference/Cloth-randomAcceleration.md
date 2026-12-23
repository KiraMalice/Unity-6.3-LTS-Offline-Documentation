---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Cloth-randomAcceleration.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Cloth-randomAcceleration.html"
source_sha256: bdf2a918821e235434037856804efd5ecae2b984ddd73a9bcbceab8dbbfe4748
---

# [Cloth](Cloth.md).randomAcceleration

[Switch to Manual](../Manual/class-Cloth.md "Go to Cloth Component in the Manual")

## Declaration

```csharp
public Vector3 randomAcceleration;
```

### Description

A random, external acceleration applied to the cloth.

Use this to simulate randomly changing forces on the cloth, such as wind turbulences waving a flag.
Additional resources: [Cloth.externalAcceleration](Cloth-externalAcceleration.md).

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    // Simulate wind going trough the X axis.
    void Start()
    {
        GetComponent<Cloth>().randomAcceleration = new Vector3(10, 0, 0);
    }
}
```
