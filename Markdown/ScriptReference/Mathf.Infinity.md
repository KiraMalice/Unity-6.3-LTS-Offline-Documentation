---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Mathf.Infinity.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Mathf.Infinity.html"
source_sha256: e1e855396378f792fa217bb6a295d3cca457bc5f26750ac2891f1e3e15eeb1fa
---

# [Mathf](Mathf.md).Infinity

[Switch to Manual](../Manual/class-Mathf.md "Go to Mathf Component in the Manual")

## Declaration

```csharp
public static float Infinity;
```

### Description

A representation of positive infinity (Read Only).

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    // Casts a ray from (0,0,0) towards (0,0,1) to the infinity and prints a message
    // if any object has touched the ray.
    // To test it, just place any object and intersect it with the white drawn line

    void Update()
    {
        // shows the line that follows the ray.
        Debug.DrawLine(Vector3.zero, Vector3.forward * 100);
        if (Physics.Raycast(Vector3.zero, Vector3.forward, Mathf.Infinity))
        {
            print("There is something in front of the object!");
        }
    }
}
```
