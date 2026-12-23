---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.IO.LowLevel.Unsafe.ReadStatus.Truncated.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.IO.LowLevel.Unsafe.ReadStatus.Truncated.html"
source_sha256: 42d4ff10b9f7178c20598388cf0f674918d8373720f199a9f791dff6a26e7da1
---

# [ReadStatus](Unity.IO.LowLevel.Unsafe.ReadStatus.md).Truncated

## Declaration

```csharp

```

### Description

The asynchronous file request has completed but one or more of the read operations were truncated.

A truncated read occurs when the [ReadCommand](Unity.IO.LowLevel.Unsafe.ReadCommand.md) describing the read operation specifies a `Size` and `Offset` that extends past the end of the target file. After the read operation is complete, use [ReadHandle.GetBytesRead](Unity.IO.LowLevel.Unsafe.ReadHandle.GetBytesRead.md) to get the total number of bytes read for a request, or ReadHandle.GetBytesReadAtIndex to get the number of bytes read for a single [ReadCommand](Unity.IO.LowLevel.Unsafe.ReadCommand.md). A truncated read does not typically indicate a problem; all data in the file is read and no extra bytes are copied to your read buffer.
