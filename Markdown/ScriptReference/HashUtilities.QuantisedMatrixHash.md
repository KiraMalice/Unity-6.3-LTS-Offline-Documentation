---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/HashUtilities.QuantisedMatrixHash.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/HashUtilities.QuantisedMatrixHash.html"
source_sha256: b0db87391cb2da37ea7c35adf95a52974d5381f3d4f3cfd035a653c9e90be41d
---

# [HashUtilities](HashUtilities.md).QuantisedMatrixHash

## Declaration

```csharp
public static void QuantisedMatrixHash(ref Matrix4x4 value,
ref Hash128 hash);
```

### Parameters

| Parameter | Description |
| --- | --- |
| value | The Matrix4x4 to hash. |
| hash | The computed hash. |

### Description

Compute a Hash128 of a Matrix4x4.

The Matrix4x4 is quantized before the hashing with a step of 0.0005.
