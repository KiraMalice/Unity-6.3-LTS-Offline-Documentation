---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Collections.NativeArrayOptions.UninitializedMemory.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Collections.NativeArrayOptions.UninitializedMemory.html"
source_sha256: 6accf9571fcec0960c41a3743e59db7fe696913b1ea656df80492cd097ec2d8b
---

# [NativeArrayOptions](Unity.Collections.NativeArrayOptions.md).UninitializedMemory

## Declaration

```csharp

```

### Description

Leaves [NativeArray<T0>](Unity.Collections.NativeArray_1.md) memory uninitialized.

Uninitialized memory can improve performance, but means that the contents of the NativeArray elements are undefined.
In performance sensitive code you might use NativeArrayOptions.Uninitialized if you want to write to the entire array right after
creating it without reading any of the elements first.
