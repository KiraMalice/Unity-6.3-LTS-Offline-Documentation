---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Vector3-sqrMagnitude.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Vector3-sqrMagnitude.html"
source_sha256: 0c1b3f297b0e17663beb0cfe7b412ceda369acf349abbe464592bec69c528764
---

# [Vector3](Vector3.md).sqrMagnitude

## Declaration

```csharp
public float sqrMagnitude;
```

### Description

Returns the squared length of this vector (Read Only).

The magnitude of a vector `v` is calculated as Mathf.Sqrt(Vector3.Dot(v, v)). However, the
Sqrt calculation is quite complicated and takes longer to execute than the normal arithmetic
operations.
Calculating the squared magnitude instead of using the [magnitude](Vector3-magnitude.md) property is much faster -
the calculation is basically the same only without the slow Sqrt call. If you are using
magnitudes simply to compare distances, then you can just as well compare squared magnitudes against
the squares of distances since the comparison will give the same result.  
  
Additional resources: [magnitude](Vector3-magnitude.md).

```csharp
using UnityEngine;
using System.Collections;

public class ExampleClass : MonoBehaviour
{
    // detects when the other transform is closer than closeDistance
    // this is faster than using Vector3.magnitude
    public Transform other;
    public float closeDistance = 5.0f;

    void Update()
    {
        if (other)
        {
            Vector3 offset = other.position - transform.position;
            float sqrLen = offset.sqrMagnitude;

            // square the distance we compare with
            if (sqrLen < closeDistance * closeDistance)
            {
                print("The other transform is close to me!");
            }
        }
    }
}
```
