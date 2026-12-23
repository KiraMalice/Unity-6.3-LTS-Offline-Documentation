---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.Dispatcher.ProcessOne.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.Dispatcher.ProcessOne.html"
source_sha256: 78c64d1c874542377c157864f8aa4e20e2fc5e79e4abcd051a42a78b5bf8eff0
---

# [Dispatcher](Search.Dispatcher.md).ProcessOne

## Declaration

```csharp
public static bool ProcessOne();
```

### Returns

**bool**
Returns true if an enqueued action was processed.

### Description

This function can called in the main thread to force the execution of one enqueued action.

This can be used to prevent the main thread from waiting for an action to be executed later. We usually use this function internally when we process a synchronous search request using [SearchService.Request](Search.SearchService.Request.md) with [SearchFlags.Synchronous](Search.SearchFlags.Synchronous.md).
