---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Loading.ContentFile.UnloadAsync.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Loading.ContentFile.UnloadAsync.html"
source_sha256: bf96aa5c469c2fb60c78bbb9617c1bf34b92791ea751a3b68a426b91d22a9347
---

# [ContentFile](Unity.Loading.ContentFile.md).UnloadAsync

## Declaration

```csharp
public Unity.Loading.ContentFileUnloadHandle UnloadAsync();
```

### Returns

**ContentFileUnloadHandle**
A handle that can be used to track the status of the unload operation.

### Description

Begin an asynchronous unload of the [ContentFile](Unity.Loading.ContentFile.md).

If you call this while a load is in progress, it will attempt to cancel the loading process.  
  
This must be called in order to release resources, even when the [ContentFile](Unity.Loading.ContentFile.md) load operation was not successful.  
  
An exception will be thrown if this [ContentFile](Unity.Loading.ContentFile.md) is being used as a dependency by another [ContentFile](Unity.Loading.ContentFile.md). In this case, the other file must be unloaded first.
