---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Mathf.Approximately.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Mathf.Approximately.html"
source_sha256: b91c1cd8e85797eebf62933d72d1d913e71b45187f0ee5eb13abb691145e3cd6
---

# [Mathf](Mathf.md).Approximately

[Switch to Manual](../Manual/class-Mathf.md "Go to Mathf Component in the Manual")

## Declaration

```csharp
public static bool Approximately(float a,
float b);
```

### Description

Compares two floating point values and returns true if they are similar.

Floating point imprecision makes comparing floats using the equals operator inaccurate.
For example, `(1.0 == 10.0 / 10.0)` might not return true every time.
Approximately() compares two floats and returns true if they are within a small value ([Epsilon](Mathf.Epsilon.md)) of each other.

```csharp
using UnityEngine;

public class ScriptExample : MonoBehaviour
{
    void Start()
    {
        if (Mathf.Approximately(1.0f, 10.0f / 10.0f))
        {
            print("The values are approximately the same");
        }
    }
}
```
