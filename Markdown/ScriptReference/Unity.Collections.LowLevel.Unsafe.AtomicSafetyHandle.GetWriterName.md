---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Collections.LowLevel.Unsafe.AtomicSafetyHandle.GetWriterName.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Collections.LowLevel.Unsafe.AtomicSafetyHandle.GetWriterName.html"
source_sha256: a203b5738a418648d42cc928b7b3395f7fb1c555ddf35f8a01b59e1c72901c74
---

# [AtomicSafetyHandle](Unity.Collections.LowLevel.Unsafe.AtomicSafetyHandle.md).GetWriterName

## Declaration

```csharp
public static string GetWriterName(Unity.Collections.LowLevel.Unsafe.AtomicSafetyHandle handle);
```

### Parameters

| Parameter | Description |
| --- | --- |
| handle | The AtomicSafetyHandle to check. |

### Returns

**string**
The name of the writer, if there is any.

### Description

Gets the debug name of the current writer on an AtomicSafetyHandle.
