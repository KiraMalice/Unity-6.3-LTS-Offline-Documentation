---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Collections.LowLevel.Unsafe.AtomicSafetyHandle.GetReaderName.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Collections.LowLevel.Unsafe.AtomicSafetyHandle.GetReaderName.html"
source_sha256: 29f1a1d90cbaa72d73136522c16729f6e769566b17e04f4e0cd0c9c35bc7e67f
---

# [AtomicSafetyHandle](Unity.Collections.LowLevel.Unsafe.AtomicSafetyHandle.md).GetReaderName

## Declaration

```csharp
public static string GetReaderName(Unity.Collections.LowLevel.Unsafe.AtomicSafetyHandle handle,
int readerIndex);
```

### Parameters

| Parameter | Description |
| --- | --- |
| handle | The AtomicSafetyHandle to check. |
| readerIndex | Index of the reader. |

### Returns

**string**
The debug name of the reader.

### Description

Gets the name of a specified job that reads from an AtomicSafetyHandle.

This is a debugging method used to produce better error messages and is not intended to be called from user code.
