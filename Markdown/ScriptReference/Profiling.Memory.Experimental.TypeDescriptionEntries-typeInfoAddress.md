---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Profiling.Memory.Experimental.TypeDescriptionEntries-typeInfoAddress.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Profiling.Memory.Experimental.TypeDescriptionEntries-typeInfoAddress.html"
source_sha256: e3a582a82e878eea0465bf3090951c92c779c29fdd192135c20e53898518b472
---

**Method group is Obsolete**

**Experimental**: this API is experimental and might be changed or removed in the future.

# [TypeDescriptionEntries](Profiling.Memory.Experimental.TypeDescriptionEntries.md).typeInfoAddress

## Declaration

```csharp
Obsolete 

public ArrayEntries<ulong> typeInfoAddress;
```

### Description

The address in memory that contains the description of this type inside the virtual machine. This can be used to match managed objects in the heap to their corresponding TypeDescription, as the first pointer of a managed object points to its type description.
