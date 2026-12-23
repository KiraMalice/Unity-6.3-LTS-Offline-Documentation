---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Collections.LowLevel.Unsafe.UnsafeUtility.CopyStructureToPtr.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Collections.LowLevel.Unsafe.UnsafeUtility.CopyStructureToPtr.html"
source_sha256: dcdd36eba584c355446104419c6bc8c36344205d5f3dd3cf70258190dc8cde17
---

# [UnsafeUtility](Unity.Collections.LowLevel.Unsafe.UnsafeUtility.md).CopyStructureToPtr

## Declaration

```csharp
public static void CopyStructureToPtr(ref T input,
void* ptr);
```

### Parameters

| Parameter | Description |
| --- | --- |
| ptr | The memory pointer to copy from. |
| input | A struct to copy data to. |

### Description

Copies sizeof(T) bytes from a memory pointer to a struct.
