---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.IO.LowLevel.Unsafe.ReadHandle.GetBytesReadArray.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.IO.LowLevel.Unsafe.ReadHandle.GetBytesReadArray.html"
source_sha256: 830ee36ef8d83a281ad2d39848cc43ef13171771b9dbf9d7a18e2ac3a2b1fa1b
---

# [ReadHandle](Unity.IO.LowLevel.Unsafe.ReadHandle.md).GetBytesReadArray

## Declaration

```csharp
public ulong* GetBytesReadArray();
```

### Returns

**ulong\***
An unsafe pointer to the array storing the number of bytes read for each ReadCommand in the request.

### Description

Returns an array containing the number of bytes read by the [ReadCommand](Unity.IO.LowLevel.Unsafe.ReadCommand.md) operations during the asynchronous file read request, where each index corresponds to the ReadCommand index.

It is not safe to retain the pointer after the ReadHandle has been disposed, as it will have been freed internally.  
  
The number of entries in the array is equal to [ReadHandle.ReadCount](Unity.IO.LowLevel.Unsafe.ReadHandle.ReadCount.md), so this can be used to find the maximum size of the array. This field (and the array itself) is resized at the start of the read.  
  
A truncated read occurs when the [ReadCommand](Unity.IO.LowLevel.Unsafe.ReadCommand.md) describing the read operation specifies a [ReadCommand.Size](Unity.IO.LowLevel.Unsafe.ReadCommand.Size.md) and [ReadCommand.Offset](Unity.IO.LowLevel.Unsafe.ReadCommand.Offset.md) that extends past the end of the target file.
