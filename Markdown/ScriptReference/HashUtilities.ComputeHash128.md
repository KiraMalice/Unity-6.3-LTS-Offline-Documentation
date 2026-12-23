---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/HashUtilities.ComputeHash128.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/HashUtilities.ComputeHash128.html"
source_sha256: 5b94300fcda5dcbf4a8243c7f82759a9eddd9d42ca888e86739681105055cf3f
---

# [HashUtilities](HashUtilities.md).ComputeHash128

## Declaration

```csharp
public static void ComputeHash128(byte[] value,
ref Hash128 hash);
```

## Declaration

```csharp
public static void ComputeHash128(ref T value,
ref Hash128 hash);
```

### Parameters

| Parameter | Description |
| --- | --- |
| value | A reference to the value to hash. |
| hash | A reference to the Hash128 to updated with the computed hash. |

### Description

Compute a 128 bit hash based on a value. the type of the value must be a value type.

```csharp
using UnityEngine;
using System.Runtime.InteropServices;

public class HashUtilitiesSample
{
    [StructLayout(LayoutKind.Sequential)]
    struct TestData
    {
        public ulong V1;
        public ulong V2;
    }

    public void ComputeHash128_ToHash128()
    {
        var message = new TestData
        {
            V1 = 0x73BC2A67F,
            V2 = 0x54B1A5C2C
        };

        Hash128 hash = new Hash128();
        HashUtilities.ComputeHash128(ref message, ref hash);
    }
}
```
