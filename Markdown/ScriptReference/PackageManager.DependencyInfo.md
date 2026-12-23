---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PackageManager.DependencyInfo.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PackageManager.DependencyInfo.html"
source_sha256: 98cebbf4cecbcb74515ef7b0198f870d24449bb182918e30bf9676ef913673c3
---

# DependencyInfo

struct in
UnityEditor.PackageManager

[Switch to Manual](../Manual/class-PackageManager.md "Go to PackageManager Component in the Manual")

## Declaration

```csharp

```

### Description

Structure that contains information about a package's dependencies, including the package name and version requirements.

- The `version` strings follow semantic versioning format.
- The dependencies of a package are defined in its `package.json` file.

```csharp
using UnityEngine;
using UnityEditor.PackageManager;
using UnityEditor.PackageManager.Requests;

[ExecuteInEditMode]
public class PackageDependencyInfoExample : MonoBehaviour
{
    ListRequest m_ListRequest;
    
    void Start()
    {
        Debug.Log("Listing packages and getting their dependency info...");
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
                    if(package.dependencies == null || package.dependencies.Length == 0)
                    {
                        outputString += "\n- No dependencies";
                    }
                    else
                    {
                        foreach (var dependency in package.dependencies)
                        {
                            outputString += $"\n- {dependency.name} ({dependency.version})";
                        }
                    }
                    Debug.Log(outputString);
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

**Related information**

- [PackageInfo](PackageManager.PackageInfo.md)
- [Client.List](PackageManager.Client.List.md)
- [Package Manifest](../Manual/upm-manifestPkg.md)
- [Semantic Versioning](https://www.semver.org)

### Properties

| Property | Description |
| --- | --- |
| [name](PackageManager.DependencyInfo-name.md) | The name of the dependency. |
| [version](PackageManager.DependencyInfo-version.md) | The version of the dependency. |
