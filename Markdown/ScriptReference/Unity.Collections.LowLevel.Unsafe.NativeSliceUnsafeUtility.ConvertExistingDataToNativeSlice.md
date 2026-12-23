---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Collections.LowLevel.Unsafe.NativeSliceUnsafeUtility.ConvertExistingDataToNativeSlice.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Collections.LowLevel.Unsafe.NativeSliceUnsafeUtility.ConvertExistingDataToNativeSlice.html"
source_sha256: 9b64dc537ec4bbcd9903c71983efd386f5698eae050bfcb27aa730d3526da4ad
---

# [NativeSliceUnsafeUtility](Unity.Collections.LowLevel.Unsafe.NativeSliceUnsafeUtility.md).ConvertExistingDataToNativeSlice

## Declaration

```csharp
public static NativeSlice<T> ConvertExistingDataToNativeSlice(void* dataPointer,
int stride,
int length);
```

### Parameters

| Parameter | Description |
| --- | --- |
| length | Number of elements in the data set. |
| dataPointer | Memory pointer to the data. |
| stride | Stride in bytes. |

### Returns

**NativeSlice<T>**
The created NativeSlice.

### Description

Creates a new NativeSlice from existing data.
