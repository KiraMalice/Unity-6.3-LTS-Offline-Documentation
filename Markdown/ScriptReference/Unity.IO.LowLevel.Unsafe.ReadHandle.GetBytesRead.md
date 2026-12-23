---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.IO.LowLevel.Unsafe.ReadHandle.GetBytesRead.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.IO.LowLevel.Unsafe.ReadHandle.GetBytesRead.html"
source_sha256: 2e79e31e97cd11ef3dcfae61ffaed4e0d44903c769ecadb06523a2d9129b4513
---

# [ReadHandle](Unity.IO.LowLevel.Unsafe.ReadHandle.md).GetBytesRead

## Declaration

```csharp
public long GetBytesRead();
```

### Returns

**long**
The total number of bytes read by the asynchronous file read request.

### Description

Returns the total number of bytes read by all the [ReadCommand](Unity.IO.LowLevel.Unsafe.ReadCommand.md) operations the asynchronous file read request.

This may not be equal to the sum of all the requested [ReadCommand.Size](Unity.IO.LowLevel.Unsafe.ReadCommand.Size.md) fields in the case of a [ReadStatus.Failed](Unity.IO.LowLevel.Unsafe.ReadStatus.Failed.md) error or a [ReadStatus.Truncated](Unity.IO.LowLevel.Unsafe.ReadStatus.Truncated.md) status.  
  
A truncated read occurs when the [ReadCommand](Unity.IO.LowLevel.Unsafe.ReadCommand.md) describing the read operation specifies a [ReadCommand.Size](Unity.IO.LowLevel.Unsafe.ReadCommand.Size.md) and [ReadCommand.Offset](Unity.IO.LowLevel.Unsafe.ReadCommand.Offset.md) that extends past the end of the target file.

---

## Declaration

```csharp
public long GetBytesRead(uint readCommandIndex);
```

### Parameters

| Parameter | Description |
| --- | --- |
| readCommandIndex | The index of the [ReadCommand](Unity.IO.LowLevel.Unsafe.ReadCommand.md) for which to retrieve the number of bytes read. |

### Returns

**long**
The number of bytes read for the specified [ReadCommand](Unity.IO.LowLevel.Unsafe.ReadCommand.md).

### Description

Returns the total number of bytes read for a specific [ReadCommand](Unity.IO.LowLevel.Unsafe.ReadCommand.md) index.

This may not be equal the requested [ReadCommand.Size](Unity.IO.LowLevel.Unsafe.ReadCommand.Size.md) fields in the case of a [ReadStatus.Failed](Unity.IO.LowLevel.Unsafe.ReadStatus.Failed.md) error or a [ReadStatus.Truncated](Unity.IO.LowLevel.Unsafe.ReadStatus.Truncated.md) status.  
  
A truncated read occurs when the [ReadCommand](Unity.IO.LowLevel.Unsafe.ReadCommand.md) describing the read operation specifies a [ReadCommand.Size](Unity.IO.LowLevel.Unsafe.ReadCommand.Size.md) and [ReadCommand.Offset](Unity.IO.LowLevel.Unsafe.ReadCommand.Offset.md) that extends past the end of the target file.
