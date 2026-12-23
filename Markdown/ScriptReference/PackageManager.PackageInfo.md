---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PackageManager.PackageInfo.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PackageManager.PackageInfo.html"
source_sha256: 4107c474f9bbac309e174d0fa2ea032ce5a2c1d2d18210dca371abe895a97650
---

# PackageInfo

class in
UnityEditor.PackageManager

[Switch to Manual](../Manual/class-PackageManager.md "Go to PackageManager Component in the Manual")

## Declaration

```csharp

```

### Description

Structure describing a Unity package.

A reference to a package in a registry, a revision of a source repository, a resource on the internet, or a package available on disk.

```csharp
using UnityEngine;
using UnityEditor.PackageManager;
using UnityEditor.PackageManager.Requests;
[ExecuteInEditMode]
public class PackageInfoExample : MonoBehaviour
{
    ListRequest m_ListRequest;

    void Start()
    {
        Debug.Log("Listing packages to get PackageInfo...");
        m_ListRequest = Client.List();
    }
    void Update()
    {
        if (m_ListRequest != null && m_ListRequest.IsCompleted)
        {
            if (m_ListRequest.Status == StatusCode.Success)
            {
                foreach (var packageInfo in m_ListRequest.Result)
                {
                    Debug.Log($"Package Name: {packageInfo.name}");
                    Debug.Log($"Package Display Name: {packageInfo.displayName}");
                    // etc.
                }
            }
            else
            {
                Debug.Log($"Package list request failed: {m_ListRequest.Error}");
            }
            m_ListRequest = null;
        }
    }
}
```

- [Request](PackageManager.Requests.Request.md)
- [Error](PackageManager.Error.md)
- [StatusCode](PackageManager.StatusCode.md)

### Properties

| Property | Description |
| --- | --- |
| [assetPath](PackageManager.PackageInfo-assetPath.md) | The asset path of the package in the AssetDatabase. |
| [author](PackageManager.PackageInfo-author.md) | An AuthorInfo instance of the author of the package. |
| [category](PackageManager.PackageInfo-category.md) | Category of the package. |
| [changelogUrl](PackageManager.PackageInfo-changelogUrl.md) | The custom URL for the changelog for the package. |
| [datePublished](PackageManager.PackageInfo-datePublished.md) | The date and time at which the package was published. |
| [dependencies](PackageManager.PackageInfo-dependencies.md) | An array of DependencyInfos listing all the packages this package directly depends on. |
| [deprecationMessage](PackageManager.PackageInfo-deprecationMessage.md) | Deprecation message for the version that this instance represents. |
| [description](PackageManager.PackageInfo-description.md) | Detailed description of the package. |
| [displayName](PackageManager.PackageInfo-displayName.md) | Friendly display name of the package. |
| [documentationUrl](PackageManager.PackageInfo-documentationUrl.md) | The custom URL for documentation for the package. |
| [errors](PackageManager.PackageInfo-errors.md) | The errors associated with the package. |
| [git](PackageManager.PackageInfo-git.md) | A GitInfo instance providing detailed information for a Git package. |
| [isDeprecated](PackageManager.PackageInfo-isDeprecated.md) | Set to `true` if the package version that this instance represents is deprecated. |
| [isDirectDependency](PackageManager.PackageInfo-isDirectDependency.md) | If the package is a direct dependency of the project. |
| [keywords](PackageManager.PackageInfo-keywords.md) | An array of keywords associated with the package. |
| [licensesUrl](PackageManager.PackageInfo-licensesUrl.md) | The custom URL for the licenses of a package. |
| [name](PackageManager.PackageInfo-name.md) | A read-only string property that contains the unique name of a package. |
| [packageId](PackageManager.PackageInfo-packageId.md) | A read-only string property that provides the full package identifier, including the package name and version. For example, "com.unity.textmeshpro@3.0.6". |
| [registry](PackageManager.PackageInfo-registry.md) | The registry where the Package Manager might find this package. |
| [repository](PackageManager.PackageInfo-repository.md) | A RepositoryInfo instance containing information the repository that the package is hosted on. |
| [resolvedDependencies](PackageManager.PackageInfo-resolvedDependencies.md) | An array of DependencyInfo instances listing all the packages this package directly or indirectly depends on and the versions they resolved to. |
| [resolvedPath](PackageManager.PackageInfo-resolvedPath.md) | The local path of the package on disk. |
| [source](PackageManager.PackageInfo-source.md) | Source of the package contents. |
| [type](PackageManager.PackageInfo-type.md) | Type of the package. |
| [version](PackageManager.PackageInfo-version.md) | Version of the package. |
| [versions](PackageManager.PackageInfo-versions.md) | A VersionsInfo instance containing information about the available versions of the package. |

### Static Methods

| Method | Description |
| --- | --- |
| [FindForAssembly](PackageManager.PackageInfo.FindForAssembly.md) | Retrieves information about the package containing an assembly, or the assembly definition used to build that assembly. |
| [FindForAssetPath](PackageManager.PackageInfo.FindForAssetPath.md) | Retrieves information about the package containing an asset based on the path of that asset. |
| [FindForPackageName](PackageManager.PackageInfo.FindForPackageName.md) | Retrieves information about the package based on the name of that package. |
| [GetAllRegisteredPackages](PackageManager.PackageInfo.GetAllRegisteredPackages.md) | Retrieves information about all packages that are currently loaded. |
| [IsPackageRegistered](PackageManager.PackageInfo.IsPackageRegistered.md) | Checks if a specific package is registered with the UnityEditor.AssetDatabase. |
