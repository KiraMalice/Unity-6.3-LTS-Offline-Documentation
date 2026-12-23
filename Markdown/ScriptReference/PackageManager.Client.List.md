---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PackageManager.Client.List.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PackageManager.Client.List.html"
source_sha256: 5996275318de99a1526d29c258b55d7877cfeecdb97f0026e193b49876e7c07d
---

# [Client](PackageManager.Client.md).List

[Switch to Manual](../Manual/class-PackageManager.md "Go to PackageManager Component in the Manual")

## Declaration

```csharp
public static PackageManager.Requests.ListRequest List();
```

## Declaration

```csharp
public static PackageManager.Requests.ListRequest List(bool offlineMode);
```

## Declaration

```csharp
public static PackageManager.Requests.ListRequest List(bool offlineMode,
bool includeIndirectDependencies);
```

### Parameters

| Parameter | Description |
| --- | --- |
| offlineMode | Specifies whether or not the Package Manager requests the latest information about the project's packages from the remote Unity package registry. When `offlineMode` is `true`, the [PackageInfo](PackageManager.PackageInfo.md) objects in the [PackageCollection](PackageManager.PackageCollection.md) returned by the Package Manager contain information obtained from the local package cache, which could be out of date. |
| includeIndirectDependencies | Set to `true` to include indirect dependencies in the [PackageCollection](PackageManager.PackageCollection.md) returned by the Package Manager. Indirect dependencies include packages referenced in the manifests of project packages or in the manifests of other indirect dependencies. Set to `false` to include only the packages listed directly in the project manifest.  **Note:** The version reported might not match the version requested in the project manifest. For more information, see [Dependency and resolution](../Manual/upm-dependencies.md). |

### Returns

**ListRequest**
A [ListRequest](PackageManager.Requests.ListRequest.md) instance, which you can use to get the [PackageCollection](PackageManager.PackageCollection.md) representing the packages used in the project from the `ListRequest.Result` property.

### Description

Lists the packages the project depends on.

Computes and returns the set of all packages that the project depends on (the resolved dependency graph) without physically downloading or installing any packages. The operation result contains only the resolved dependency graph as a [PackageCollection](PackageManager.PackageCollection.md).  
  
 `List()` is an asynchronous operation. Before the operation is complete, you can use the `ListRequest` instance to monitor the asynchronous operation.  
  
 **Note:** Make sure any other Client operations have completed before calling this method. For more information, see the note on the [Client](PackageManager.Client.md) class reference page.
Additional resources: [PackageInfo.GetAllRegisteredPackages](PackageManager.PackageInfo.GetAllRegisteredPackages.md)
