---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Collections.NativeSlice_1.SliceConvert.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Collections.NativeSlice_1.SliceConvert.html"
source_sha256: 0d136f614ca7d96969a9e0a6c099b37f6f35ba62b86a0b88d49f0c6715fffdc4
---

# [NativeSlice<T0>](Unity.Collections.NativeSlice_1.md).SliceConvert

## Declaration

```csharp
public NativeSlice<U> SliceConvert();
```

### Returns

**NativeSlice<U>**
A new [NativeSlice<T0>](Unity.Collections.NativeSlice_1.md) that views the same memory, but is reinterpreted as the target type.

### Description

Reinterprets a NativeSlice with a different data type (type punning).
