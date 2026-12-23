---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Cloth-externalAcceleration.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Cloth-externalAcceleration.html"
source_sha256: d10a8ab7175979075c34fd7b133e21fc20a597b2130f1fb9e3a7770aa7f128fb
---

# [Cloth](Cloth.md).externalAcceleration

[Switch to Manual](../Manual/class-Cloth.md "Go to Cloth Component in the Manual")

## Declaration

```csharp
public Vector3 externalAcceleration;
```

### Description

A constant, external acceleration applied to the cloth.

Use this to simulate constant forces on the cloth, such as wind waving a flag.
Additional resources: [Cloth.randomAcceleration](Cloth-randomAcceleration.md).

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    // Make this cloth fall at half speed (if is affected by gravity).
    void Start()
    {
        GetComponent<Cloth>().externalAcceleration =  -Physics.gravity / 2;
    }
}
```
