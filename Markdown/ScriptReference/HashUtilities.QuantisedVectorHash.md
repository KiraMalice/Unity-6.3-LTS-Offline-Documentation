---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/HashUtilities.QuantisedVectorHash.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/HashUtilities.QuantisedVectorHash.html"
source_sha256: 92db972f6559c1dbdf85e2d10db2132815c37f88413d1754f9b8d99f18e69c58
---

# [HashUtilities](HashUtilities.md).QuantisedVectorHash

## Declaration

```csharp
public static void QuantisedVectorHash(ref Vector3 value,
ref Hash128 hash);
```

### Parameters

| Parameter | Description |
| --- | --- |
| hash | The Vector3 to hash. |
| value | The computed hash. |

### Description

Compute a Hash128 of a Vector3.

The Vector3 is quantized before the hashing with a step of 0.0005.
