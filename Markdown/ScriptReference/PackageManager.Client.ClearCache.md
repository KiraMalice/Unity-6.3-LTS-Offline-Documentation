---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PackageManager.Client.ClearCache.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PackageManager.Client.ClearCache.html"
source_sha256: fdf4721f3cef9a88b12b20d0897a1fa34bd5ebd4c2bb0866069993a9e8ab0b98
---

# [Client](PackageManager.Client.md).ClearCache

[Switch to Manual](../Manual/class-PackageManager.md "Go to PackageManager Component in the Manual")

## Declaration

```csharp
public static PackageManager.Requests.ClearCacheRequest ClearCache();
```

### Returns

**ClearCacheRequest**
A [ClearCacheRequest](PackageManager.Requests.ClearCacheRequest.md) instance, which you can use to get the [StatusCode](PackageManager.StatusCode.md) to know if the operation completed successfully.

### Description

Empties the package cache.

Empties the [global package cache](../Manual/upm-cache.md). Clearing the cache will free disk space. However, if a package removed from the cache needs to be installed in a project, it will be downloaded. As a result, reinstalling the package will take longer.  
  
 `ClearCache()` is an asynchronous operation. Before the operation is complete, you can use the `ClearCacheRequest` instance to monitor the asynchronous operation.  
  
 **Note:** Make sure any other Client operations have completed before calling this method. For more information, refer to the note on the [Client](PackageManager.Client.md) class reference page.
