---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Profiling.Memory.Experimental.PackedMemorySnapshot.Convert.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Profiling.Memory.Experimental.PackedMemorySnapshot.Convert.html"
source_sha256: 7e7274ac518ba3ae74b29a90c40236ddb833dd8de28d2be7f05a3846c5e4a40a
---

**Method group is Obsolete**

**Experimental**: this API is experimental and might be changed or removed in the future.

# [PackedMemorySnapshot](Profiling.Memory.Experimental.PackedMemorySnapshot.md).Convert

## Declaration

```csharp
Obsolete 


public static bool Convert(PackedMemorySnapshot snapshot,
string writePath);
```

### Parameters

| Parameter | Description |
| --- | --- |
| snapshot | The old format snapshot object. |
| writePath | Destination path and file name for the file containing the converted snapshot. |

### Returns

**bool**
True if the conversion was successful; otherwise false.

### Description

Converts the specified old format MemoryProfiler.PackedMemorySnapshot object to a new PackedMemorySnapshot format object and writes it to the location and file name specified the the write path.
