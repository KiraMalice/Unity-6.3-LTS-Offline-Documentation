---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LightTransport.ReferenceContext.Flush.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LightTransport.ReferenceContext.Flush.html"
source_sha256: 6d9de613a8b15b775f8bf99a63bc551b286a3b259ba91b151f1f84df8c741234
---

# [ReferenceContext](LightTransport.ReferenceContext.md).Flush

## Declaration

```csharp
public bool Flush();
```

### Returns

**bool**
True if the flush was successful.

### Description

Flush the device context.

Start execution of the enqueued operations on the device. On some platforms the underlying implementation or driver flushes automatically, on others it is up to the user to call Flush. The Flush method returns immediately.
