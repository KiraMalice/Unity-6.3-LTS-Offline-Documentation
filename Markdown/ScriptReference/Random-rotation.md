---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Random-rotation.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Random-rotation.html"
source_sha256: 470adbd87fbcf88371686c08200718745c35ecd5ca50606d9b978234948fc687
---

# [Random](Random.md).rotation

[Switch to Manual](../Manual/class-Random.md "Go to Random Component in the Manual")

## Declaration

```csharp
public static Quaternion rotation;
```

### Description

Returns a random rotation (Read Only).

Randomize the `x`, `y`, `z`, and `w` of a [Quaternion](Quaternion.md) each to [-1.0..1.0] (inclusive) via [Range](Random.Range.md) and normalize the result. See also [rotationUniform](Random-rotationUniform.md) for a slower but higher quality algorithm.

```csharp
using UnityEngine;

// Click the "Rotate!" button and a rotation will be applied

public class ExampleClass : MonoBehaviour
{
    void OnGUI()
    {
        if (GUI.Button(new Rect(10, 10, 100, 50), "Rotate!"))
        {
            transform.rotation = Random.rotation;
        }
    }
}
```
