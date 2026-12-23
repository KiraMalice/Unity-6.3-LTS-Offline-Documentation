---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LightTransport.ReferenceContext.IsCompleted.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LightTransport.ReferenceContext.IsCompleted.html"
source_sha256: aa59cdb55f3924ba1a770632ed611d8fd30770a89eb04707de506fac48e6a36d
---

# [ReferenceContext](LightTransport.ReferenceContext.md).IsCompleted

## Declaration

```csharp
public bool IsCompleted(LightTransport.EventID id);
```

### Parameters

| Parameter | Description |
| --- | --- |
| id | ID of the event to query. |

### Returns

**bool**
True if the asynchronous operation has completed.

### Description

Returns true if the asynchronous operation completed.

Operations always complete immediately when queued on the [ReferenceContext](LightTransport.ReferenceContext.md). This method will always return true.
