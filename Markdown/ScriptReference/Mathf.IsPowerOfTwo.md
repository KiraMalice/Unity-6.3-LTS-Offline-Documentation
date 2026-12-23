---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Mathf.IsPowerOfTwo.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Mathf.IsPowerOfTwo.html"
source_sha256: 5c30a0acb0891829fa869c75fe0b7fb4313f4a0e3bcd010517b29d44bb7a0d36
---

# [Mathf](Mathf.md).IsPowerOfTwo

[Switch to Manual](../Manual/class-Mathf.md "Go to Mathf Component in the Manual")

## Declaration

```csharp
public static bool IsPowerOfTwo(int value);
```

### Description

Returns true if the value is power of two.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void Start()
    {
        // prints false
        Debug.Log(Mathf.IsPowerOfTwo(7));

        // prints true
        Debug.Log(Mathf.IsPowerOfTwo(32));
    }
}
```
