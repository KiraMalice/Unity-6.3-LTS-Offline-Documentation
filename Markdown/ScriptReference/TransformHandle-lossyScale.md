---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TransformHandle-lossyScale.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TransformHandle-lossyScale.html"
source_sha256: fcfa380c04021f93b4c37b2a4f6bf82f89e848e88ed95603b9c3e877d6d399fb
---

# [TransformHandle](TransformHandle.md).lossyScale

[Switch to Manual](../Manual/class-TransformHandle.md "Go to TransformHandle Component in the Manual")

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
        print(transformHandle.lossyScale);
    }
}
```
