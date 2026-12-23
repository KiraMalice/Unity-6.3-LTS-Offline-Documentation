---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PackageManager.Client.AddAndRemove.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PackageManager.Client.AddAndRemove.html"
source_sha256: ea98517b3bb472f989a1682aac419462fabdd36657582ea5c2207c7b65fd004c
---

# [Client](PackageManager.Client.md).AddAndRemove

[Switch to Manual](../Manual/class-PackageManager.md "Go to PackageManager Component in the Manual")

## Declaration

```csharp
public static PackageManager.Requests.AddAndRemoveRequest AddAndRemove(string[] packagesToAdd,
string[] packagesToRemove);
```

### Parameters

| Parameter | Description |
| --- | --- |
| packagesToAdd | An array of strings representing the package(s) to be added:    - To install a specific version of a package, use a package identifier ("name@version"). This is the only way to install a [pre-release](../Manual/pack-preview.md) version.  - To install the latest compatible ([released](../Manual/pack-safe.md)) version of a package, specify only the package [name](../Manual/upm-manifestPkg.md).  - To install a git package, specify a [git url](../Manual/upm-git.md).  - To install a [local](../Manual/upm-localpath.md) package, specify a value in the format "file:/path/to/package/folder".  - To install a [local tarball](../Manual/upm-localpath.md) package, specify a value in the format "file:/path/to/package-file.tgz".    `ArgumentException` is thrown if `packagesToAdd` contains `null` or empty values. |
| packagesToRemove | An array of strings representing the names of package(s) to be removed.    `ArgumentException` is thrown if `packagesToRemove` contains `null` or empty values. |

### Returns

**AddAndRemoveRequest**
An [AddAndRemoveRequest](PackageManager.Requests.AddAndRemoveRequest.md) instance, which you can use to get the [PackageCollection](PackageManager.PackageCollection.md) representing the package that were added and removed from the project from the `AddAndRemoveRequest.Result` property.

### Description

Adds package dependencies to the project and removes package dependencies from the project. Requesting different dependencies often leads to changing installed packages, but only after the Package Manager constructs a dependency graph to solve any version conflicts. For more information, see [Dependency and resolution](../Manual/upm-dependencies.md).
  
  
Calling this function is much more efficient than calling the Add and Remove functions several times because for this function, the Package Manager only has to solve the dependency list once, instead of constructing a new dependency graph after each call.

`ArgumentException` is thrown if both `packagesToAdd` and `packagesToRemove` are `null` or empty.  
  
 `AddAndRemove()` is an asynchronous operation. Before the operation is complete, you can use the `AddAndRemoveRequest` instance to monitor the asynchronous operation.  
  
 **Note:** Make sure any other Client operations have completed before calling this method. For more information, see the note on the [Client](PackageManager.Client.md) class reference page.
