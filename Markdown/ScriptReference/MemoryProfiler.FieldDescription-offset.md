---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/MemoryProfiler.FieldDescription-offset.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/MemoryProfiler.FieldDescription-offset.html"
source_sha256: a7ef80a8346e83ff25d60decda947e2d659b0d8cd8d280a898b52a8231d6a3e7
---

**Method group is Obsolete**

# [FieldDescription](MemoryProfiler.FieldDescription.md).offset

## Declaration

```csharp
Obsolete 

public int offset;
```

### Description

Offset of this field.

This offset of this field, from the address of the managed object start (including the object header). If offset is -1, it means this field is a ThreadLocal field. If the field is static, this offset indexes into the TypeDescription.staticFieldBytes.
