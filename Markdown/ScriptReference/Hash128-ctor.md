---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Hash128-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Hash128-ctor.html"
source_sha256: c9ad3d6f9981941c50e30df912fd88ec18c73a615b83aaf39dcc97d7530afe2b
---

# Hash128 Constructor

## Declaration

```csharp
public Hash128(uint u32_0,
uint u32_1,
uint u32_2,
uint u32_3);
```

## Declaration

```csharp
public Hash128(ulong u64_0,
ulong u64_1);
```

### Parameters

| Parameter | Description |
| --- | --- |
| u32\_0 | First 32 bits of hash value. |
| u32\_1 | Second 32 bits of hash value. |
| u32\_2 | Third 32 bits of hash value. |
| u32\_3 | Fourth 32 bits of hash value. |
| u64\_0 | First 64 bits of hash value. |
| u64\_1 | Second 64 bits of hash value. |

### Description

Directly initialize a Hash128 with a 128-bit value.

To compute hash value of some data, use [Hash128.Compute](Hash128.Compute.md) function.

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
