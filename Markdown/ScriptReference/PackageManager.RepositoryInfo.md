---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PackageManager.RepositoryInfo.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PackageManager.RepositoryInfo.html"
source_sha256: c2ec5fbb57ed5908778f2d3f219d6c590014705c8b77d322f14adf23a9620262
---

# RepositoryInfo

class in
UnityEditor.PackageManager

[Switch to Manual](../Manual/class-PackageManager.md "Go to PackageManager Component in the Manual")

## Declaration

```csharp

```

### Description

Information about a repository that contains the source code of a package, including the repository type and URL.

- This information is used mostly with Git repositories.
- All the properties can be null, for example when the repository information is not provided.

```csharp
using UnityEngine;
using UnityEditor.PackageManager;
using UnityEditor.PackageManager.Requests;

[ExecuteInEditMode]
public class PackageRepositoryInfoExample : MonoBehaviour
{
    ListRequest m_ListRequest;
    
    void Start()
    {
        Debug.Log("Listing packages and getting their repository info...");
        m_ListRequest = Client.List();
    }
    void Update()
    {
        if (m_ListRequest != null && m_ListRequest.IsCompleted)
        {
            if (m_ListRequest.Status == StatusCode.Success)
            {
                foreach (var package in m_ListRequest.Result)
                {
                    var outputString = $"Dependencies for {package.name}:";
                    if (package.repository != null)
                    {
                        Debug.Log($"Repository info for {package.name}:" +
                            $"\n- Type: {package.repository.type}" +
                            $"\n- URL: {package.repository.url}" +
                            (string.IsNullOrEmpty(package.repository.revision) ? "" : $"\n- Revision: {package.repository.revision}"));
                    }
                }
            }
            m_ListRequest = null;
        }
    }
}
```

**Related information**

- [PackageInfo](PackageManager.PackageInfo.md)
- [GitInfo](PackageManager.GitInfo.md)
- [Package Manifest](../Manual/upm-manifestPkg.md)

### Properties

| Property | Description |
| --- | --- |
| [path](PackageManager.RepositoryInfo-path.md) | The relative path to the package root in the repository, if it is different from the repository root. |
| [revision](PackageManager.RepositoryInfo-revision.md) | The revision id corresponding to the package version. |
| [type](PackageManager.RepositoryInfo-type.md) | The type of the repository, e.g. git. |
| [url](PackageManager.RepositoryInfo-url.md) | The url to the source code repository. |
