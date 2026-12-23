---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LightTransport.IntegrationContext.Dispose.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LightTransport.IntegrationContext.Dispose.html"
source_sha256: 2f3f23da20deccf71d8102848b1d2a200bee050e12573db85a96d5ef391901d7
---

# [IntegrationContext](LightTransport.IntegrationContext.md).Dispose

## Declaration

```csharp
public void Dispose();
```

### Description

Perform a dispose operation.

Releases all resources associated with the integration context, including native memory, cached data structures, and GPU resources. This method should be called when the context is no longer needed to prevent resource leaks.  
  
The context becomes invalid after disposal and should not be used for further operations.
