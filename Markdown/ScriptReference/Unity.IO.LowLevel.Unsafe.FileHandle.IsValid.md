---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.IO.LowLevel.Unsafe.FileHandle.IsValid.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.IO.LowLevel.Unsafe.FileHandle.IsValid.html"
source_sha256: 8839ecb4307389ddf7c9fd8ae1104eea5b8e16cfa08a91315e9119618f8b19be
---

# [FileHandle](Unity.IO.LowLevel.Unsafe.FileHandle.md).IsValid

## Declaration

```csharp
public bool IsValid();
```

### Returns

**bool**
True, if this FileHandle represents an open file; otherwise, false.

### Description

Reports whether this FileHandle instance is valid.

A FileHandle is invalid if the open operation failed or the FileHandle has been closed. (Creating a new FileHandle object is also invalid.)
