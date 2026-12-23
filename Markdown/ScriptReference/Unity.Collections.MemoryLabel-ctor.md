---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Collections.MemoryLabel-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Collections.MemoryLabel-ctor.html"
source_sha256: 417cb534e60004ab0b777a7b918208a5c270106364dfb699974f38d5aaa5f456
---

# MemoryLabel Constructor

## Declaration

```csharp
public MemoryLabel(string areaName,
string objectName,
Unity.Collections.Allocator allocator);
```

### Parameters

| Parameter | Description |
| --- | --- |
| areaName | The name of the memory area. |
| objectName | The name of the object being labeled. |
| allocator | The allocator to use. Defaults to [Allocator.Persistent](Unity.Collections.Allocator.Persistent.md). Only [Allocator.Persistent](Unity.Collections.Allocator.Persistent.md) and [Allocator.Domain](Unity.Collections.Allocator.Domain.md) support memory labeling. |

### Description

Initializes a new instance of the [MemoryLabel](Unity.Collections.MemoryLabel.md) struct.

Creates a new memory label with the specified area name, object name, and allocator.
Attempting to create a memory label with empty strings for the area name or object name, or with an unsupported allocator, throws an exception.  
  
You can create multiple memory labels with the same area name and object name. However, for the purposes of memory tracking, this is equivalent to reusing a previously created label.
Creating a memory label is a thread-safe operation.
