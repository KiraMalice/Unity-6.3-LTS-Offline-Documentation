---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Transform-lossyScale.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Transform-lossyScale.html"
source_sha256: fe529ddf2572e83b1ab97c7ee4982356d104ec462ed1205a5022def10d6388ac
---

# [Transform](Transform.md).lossyScale

[Switch to Manual](../Manual/class-Transform.md "Go to Transform Component in the Manual")

## Declaration

```csharp
public Vector3 lossyScale;
```

### Description

The global scale of the object (Read Only).

Please note that if you have a parent transform with scale and a child that is arbitrarily rotated, the scale will be skewed.
Thus scale can not be represented correctly in a 3 component vector but only a 3x3 matrix.
Such a representation is quite inconvenient to work with however.
lossyScale is a convenience property that attempts to match the actual world scale as much as it can.
If your objects are not skewed the value will be completely correct and
most likely the value will not be very different if it contains skew too.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void Start()
    {
        print(transform.lossyScale);
    }
}
```
