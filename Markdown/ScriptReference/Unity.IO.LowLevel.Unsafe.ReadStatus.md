---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.IO.LowLevel.Unsafe.ReadStatus.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.IO.LowLevel.Unsafe.ReadStatus.html"
source_sha256: fbb2e978c0532aca4b03ee5680d95cd769aae8fb34dec2f5290a3413a5db8ddb
---

# ReadStatus

enumeration

## Declaration

```csharp

```

### Description

The state of an asynchronous file request.

These enumerations represent the raw underlying states of an asynchronous file request.  
  
When submitted, all requests enter the [ReadStatus.InProgress](Unity.IO.LowLevel.Unsafe.ReadStatus.InProgress.md) state while they are pending execution or in progress. On completion, the state changes to [ReadStatus.Complete](Unity.IO.LowLevel.Unsafe.ReadStatus.Complete.md), [ReadStatus.Truncated](Unity.IO.LowLevel.Unsafe.ReadStatus.Truncated.md) or [ReadStatus.Failed](Unity.IO.LowLevel.Unsafe.ReadStatus.Failed.md). If the read is canceled before completion, the state becomes [ReadStatus.Canceled](Unity.IO.LowLevel.Unsafe.ReadStatus.Canceled.md).  
  
A truncated read occurs when attempting to access beyond the end of a file.

### Properties

| Property | Description |
| --- | --- |
| [Complete](Unity.IO.LowLevel.Unsafe.ReadStatus.Complete.md) | The asynchronous file request completed successfully and all read operations within it were completed in full. |
| [InProgress](Unity.IO.LowLevel.Unsafe.ReadStatus.InProgress.md) | The asynchronous file request is in progress. |
| [Failed](Unity.IO.LowLevel.Unsafe.ReadStatus.Failed.md) | One or more of the asynchronous file request's read operations have failed. |
| [Truncated](Unity.IO.LowLevel.Unsafe.ReadStatus.Truncated.md) | The asynchronous file request has completed but one or more of the read operations were truncated. |
| [Canceled](Unity.IO.LowLevel.Unsafe.ReadStatus.Canceled.md) | The asynchronous file request was canceled before the read operations were completed. |
