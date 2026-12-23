---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Vector3-operator_eq.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Vector3-operator_eq.html"
source_sha256: 655966eb857faec04f48b9be5e00039a7bc92f30bc30e72f574c48dc9e023ae2
---

# [Vector3](Vector3.md).operator ==

## Declaration

```csharp
public static bool operator ==(Vector3 lhs,
Vector3 rhs);
```

### Parameters

| Parameter | Description |
| --- | --- |
| lhs | The first vector to compare. |
| rhs | The second vector to compare. |

### Description

Returns true if two vectors are approximately equal.

To allow for floating point inaccuracies, the two vectors are considered equal if the magnitude of their difference is less than 1e-5.  
  
Additional resources: [Equals](Vector3.Equals.md)

```csharp
using UnityEngine;
using System.Collections;

public class ExampleClass : MonoBehaviour
{
    public Transform other;

    void Example()
    {
        if (other && transform.position == other.position)
        {
            print("I'm at the same place as the other transform!");
        }
    }
}
```
