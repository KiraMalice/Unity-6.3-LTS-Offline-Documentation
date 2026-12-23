---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PackageManager.Client.SearchAll.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PackageManager.Client.SearchAll.html"
source_sha256: f70ee19266b80c351c02cb68fc2eccc356fb63268f2167fb5b4818df08c9cde3
---

# [Client](PackageManager.Client.md).SearchAll

[Switch to Manual](../Manual/class-PackageManager.md "Go to PackageManager Component in the Manual")

## Declaration

```csharp
public static PackageManager.Requests.SearchRequest SearchAll();
```

## Declaration

```csharp
public static PackageManager.Requests.SearchRequest SearchAll(bool offlineMode);
```

### Parameters

| Parameter | Description |
| --- | --- |
| offlineMode | Specifies whether or not the Package Manager requests the latest information about the project's packages from the remote Unity package registry. When `offlineMode` is `true`, the [PackageInfo](PackageManager.PackageInfo.md) objects returned by the Package Manager contain information obtained from the local package cache, which could be out of date. |

### Returns

**SearchRequest**
A [SearchRequest](PackageManager.Requests.SearchRequest.md) instance, which you can use to get the array of [PackageInfo](PackageManager.PackageInfo.md) objects representing the packages matching the search criteria from the `SearchRequest.Result` property.

### Description

Searches for all discoverable packages compatible with the current Unity version.

This operation issues a request to the main Unity package registry.  
  
 `SearchAll()` is an asynchronous operation. Before the operation is complete, you can use the `SearchRequest` instance to monitor the asynchronous operation.  
  
   
**Note:** Make sure any other Client operations have completed before calling this method. For more information, see the note on the [Client](PackageManager.Client.md) class reference page.
