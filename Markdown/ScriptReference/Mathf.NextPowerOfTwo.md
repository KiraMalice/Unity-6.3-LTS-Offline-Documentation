---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Mathf.NextPowerOfTwo.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Mathf.NextPowerOfTwo.html"
source_sha256: 5e29551b4bff69e6922f6cd1f55c5ca0f6420ecddbc8101993c9ee97e77cf52e
---

# [Mathf](Mathf.md).NextPowerOfTwo

[Switch to Manual](../Manual/class-Mathf.md "Go to Mathf Component in the Manual")

## Declaration

```csharp
public static int NextPowerOfTwo(int value);
```

### Description

Returns the next power of two that is equal to, or greater than, the argument.

```csharp
using UnityEngine;

public class ExampleClass : MonoBehaviour
{
    void Start()
    {
        //Prints 8 to the console
        Debug.Log(Mathf.NextPowerOfTwo(7));

        //Prints 256 to the console
        Debug.Log(Mathf.NextPowerOfTwo(139));

        //Prints 256 to the console
        Debug.Log(Mathf.NextPowerOfTwo(256));
    }
}
```
