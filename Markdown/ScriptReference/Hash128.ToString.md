---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Hash128.ToString.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Hash128.ToString.html"
source_sha256: 169fd08642b1a7b0ea8f2d444a62a18437e8601bdebba0160b5853e5d6ef743f
---

# [Hash128](Hash128.md).ToString

## Declaration

```csharp
public string ToString();
```

### Description

Convert a Hash128 to string.

This creates a string that is 32 characters long. Each of the 16 hash bytes is represented as two hexadecimal characters.

```csharp
using UnityEngine;

public class ExampleScript : MonoBehaviour
{
    void Start()
    {
        var hash = new Hash128(0x01020304, 0xaabbccdd, 0x12345678, 0xbaadc0de);
        // prints "04030201ddccbbaa78563412dec0adba",
        // because the hash values are in little-endian byte order
        Debug.Log(hash.ToString());
    }
}
```

Additional resources: [Hash128.Parse](Hash128.Parse.md).
