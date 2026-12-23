---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.AsyncGPUReadbackRequest-done.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.AsyncGPUReadbackRequest-done.html"
source_sha256: a61235e69d65bb63f54e6c4a316329a37e1169bf8b3caa32c62786ec5f888f5a
---

# [AsyncGPUReadbackRequest](Rendering.AsyncGPUReadbackRequest.md).done

## Declaration

```csharp
public bool done;
```

### Description

Checks whether the request has been processed.

If an error has occurred during processing, then calling [AsyncGPUReadbackRequest.hasError](Rendering.AsyncGPUReadbackRequest-hasError.md) on this request will return true.
