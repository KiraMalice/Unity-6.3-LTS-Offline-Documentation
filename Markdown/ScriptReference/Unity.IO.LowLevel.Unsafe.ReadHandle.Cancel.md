---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.IO.LowLevel.Unsafe.ReadHandle.Cancel.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.IO.LowLevel.Unsafe.ReadHandle.Cancel.html"
source_sha256: 284c9e914b61c0079811bf815dcfd2f3c13cbaeaa2bee4f959e5f36ad0f84b81
---

# [ReadHandle](Unity.IO.LowLevel.Unsafe.ReadHandle.md).Cancel

## Declaration

```csharp
public void Cancel();
```

### Description

Cancels the [AsyncReadManager.Read](Unity.IO.LowLevel.Unsafe.AsyncReadManager.Read.md) operation on this handle.

If the read operation has already begun, the operation still completes. Only operations waiting in the queue can be canceled.
