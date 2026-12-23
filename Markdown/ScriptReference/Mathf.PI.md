---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Mathf.PI.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Mathf.PI.html"
source_sha256: 15d9fc283b55b74797c72ed16e50c82963d9b573ffbe63c5af9490d7d4355f7e
---

# [Mathf](Mathf.md).PI

[Switch to Manual](../Manual/class-Mathf.md "Go to Mathf Component in the Manual")

## Declaration

```csharp
public static float PI;
```

### Description

The well-known *3.14159265358979...* value (Read Only).

The ratio of the circumference of a circle to its diameter. Note that this value is a 32-bit floating point number i.e. a `float`. Approximately seven digits of precision are provided.

```csharp
using UnityEngine;
using System.Collections;

public class ExampleClass : MonoBehaviour
{
    public float radius = 5;

    void Start()
    {
        float perimeter = 2.0f * Mathf.PI * radius;
        Debug.Log("The perimeter of the circle is: " + perimeter);
    }
}
```
