---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TextAsset.GetData.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TextAsset.GetData.html"
source_sha256: bb80f202dfa10846c89b7f0d71df587774162367e4dc68d3255c82f944d1c5bc
---

# [TextAsset](TextAsset.md).GetData

[Switch to Manual](../Manual/class-TextAsset.md "Go to TextAsset Component in the Manual")

## Declaration

```csharp
public NativeArray<T> GetData();
```

### Returns

**NativeArray<T>**
A reference to an array in native code that provides access to the raw asset data.

### Description

Gets raw text asset data.

It works similarly to the [bytes](TextAsset-bytes.md) property, but TextAsset.GetData doesn't
allocate any memory; the `NativeArray` the function returns points directly to the asset data buffer.  
  
Because this array doesn't represent a new allocation, you don't need to call `Dispose` on it and the
TextAsset.GetData function is the fastest way to access raw asset bytes as a result.  
  
If the text asset is modified or destroyed, the array becomes invalid since it now points to invalid memory.  
  
If the asset data size (see [dataSize](TextAsset-dataSize.md)) isn't a multiple of the size of the `T` struct, Unity throws an exception.  
  
Additional resources: [bytes](TextAsset-bytes.md), [text](TextAsset-text.md), [dataSize](TextAsset-dataSize.md), [Text Assets](../Manual/class-TextAsset.md).
