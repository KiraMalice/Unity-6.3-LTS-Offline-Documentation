---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Vector3-operator_ne.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Vector3-operator_ne.html"
source_sha256: 0bc4f43df32617436b99a6c3aa0d87d899c416a540293f117800178767c9a04b
---

# [Vector3](Vector3.md).operator !=

## Declaration

```csharp
public static bool operator !=(Vector3 lhs,
Vector3 rhs);
```

### Parameters

| Parameter | Description |
| --- | --- |
| lhs | The first vector to compare. |
| rhs | The second vector to compare. |

### Description

Returns true if vectors are different.

Very close vectors are treated as being equal.

```csharp
using UnityEngine;
using System.Collections;

public class ExampleClass : MonoBehaviour
{
    public Transform other;

    void Example()
    {
        if (other && transform.position != other.position)
        {
            print("I'm at the different place than the other transform!");
        }
    }
}
```
