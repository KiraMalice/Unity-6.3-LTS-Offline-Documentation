---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Collections.LowLevel.Unsafe.UnsafeUtility.CopyPtrToStructure.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Collections.LowLevel.Unsafe.UnsafeUtility.CopyPtrToStructure.html"
source_sha256: 527f0ffb69e6772ddb445124a18a851035d7328d3335e14399c55fec3ad32895
---

# [UnsafeUtility](Unity.Collections.LowLevel.Unsafe.UnsafeUtility.md).CopyPtrToStructure

## Declaration

```csharp
public static void CopyPtrToStructure(void* ptr,
out T output);
```

### Parameters

| Parameter | Description |
| --- | --- |
| ptr | The memory pointer to copy from. |
| output | A struct to copy data to. |

### Description

Copies sizeof(T) bytes from a memory pointer to a struct.
