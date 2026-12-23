---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Mathf.ClosestPowerOfTwo.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Mathf.ClosestPowerOfTwo.html"
source_sha256: 699b068b0377bb805c0e67b4c68f344568c22169cd4470bd4ad9a792b2684ee4
---

# [Mathf](Mathf.md).ClosestPowerOfTwo

[Switch to Manual](../Manual/class-Mathf.md "Go to Mathf Component in the Manual")

## Declaration

```csharp
public static int ClosestPowerOfTwo(int value);
```

### Description

Returns the closest power of two value.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void Start()
    {
        // prints 8
        Debug.Log(Mathf.ClosestPowerOfTwo(7));

        // prints 16
        Debug.Log(Mathf.ClosestPowerOfTwo(19));
    }
}
```
