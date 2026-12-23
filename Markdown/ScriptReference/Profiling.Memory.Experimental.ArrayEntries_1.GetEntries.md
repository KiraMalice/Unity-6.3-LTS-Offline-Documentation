---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Profiling.Memory.Experimental.ArrayEntries_1.GetEntries.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Profiling.Memory.Experimental.ArrayEntries_1.GetEntries.html"
source_sha256: 44f4d32007f4087155264883f0397511df965dff7237dc368cacc3d20b5cef81
---

**Method group is Obsolete**

**Experimental**: this API is experimental and might be changed or removed in the future.

# [ArrayEntries<T0>](Profiling.Memory.Experimental.ArrayEntries_1.md).GetEntries

## Declaration

```csharp
Obsolete 


public void GetEntries(uint indexStart,
uint numEntries,
ref T[] dataOut);
```

### Parameters

| Parameter | Description |
| --- | --- |
| indexStart | Index to start indexing the entries. |
| numEntries | Number of elements to retrieve. |
| dataOut | An array to store the returned data in. |

### Description

Retrieves a subset of entries in an array.

GetEntries retrieves the number of entries specified by the numEntries parameter, starting at index as specified by the indexStart Parameter. The entries are written to the array specified by the dataOut parameter.  
  
The method throws an IOException if you try to retrieve entries past the end of the of array (entryIndex plus numEntries is greater than the number of entries in the array) or the number of entries to retrieve is greater than the size of the dataOut array.
