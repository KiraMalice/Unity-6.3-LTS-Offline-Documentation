---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.IO.LowLevel.Unsafe.ReadCommand.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.IO.LowLevel.Unsafe.ReadCommand.html"
source_sha256: e4fca6a4b1b44f1e6717b1f27c0ac8ad9ddff93b7991941aade71531037173f7
---

# ReadCommand

struct in
Unity.IO.LowLevel.Unsafe

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

Describes the offset, size, and destination buffer of a single read operation.

If the asynchronous file read request results in a [ReadStatus.Truncated](Unity.IO.LowLevel.Unsafe.ReadStatus.Truncated.md) or [ReadStatus.Failed](Unity.IO.LowLevel.Unsafe.ReadStatus.Failed.md) state the `Size` field will be updated with the actual number of bytes read.

### Properties

| Property | Description |
| --- | --- |
| [Buffer](Unity.IO.LowLevel.Unsafe.ReadCommand.Buffer.md) | The buffer that receives the read data. |
| [Offset](Unity.IO.LowLevel.Unsafe.ReadCommand.Offset.md) | The offset where the read begins, within the file. |
| [Size](Unity.IO.LowLevel.Unsafe.ReadCommand.Size.md) | The size of the read in bytes. |
