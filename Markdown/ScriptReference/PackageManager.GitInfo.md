---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PackageManager.GitInfo.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PackageManager.GitInfo.html"
source_sha256: 6e7369d14c35e932daf1bfbc37961e5120aabd8c2eaa74f1801924820548678e
---

# GitInfo

class in
UnityEditor.PackageManager

[Switch to Manual](../Manual/class-PackageManager.md "Go to PackageManager Component in the Manual")

## Declaration

```csharp

```

### Description

Identifies a specific revision for a [Git package](../Manual/upm-git.md) using a Git commit hash.

- Available only for packages installed from Git repositories.
- The hash property always contains the full commit hash.
- The revision property can contain a branch name, tag, or commit hash, depending on how the package was installed.

```csharp
using System;
using UnityEngine;
using UnityEditor.PackageManager;
using UnityEditor.PackageManager.Requests;

[ExecuteInEditMode]
public class PackageGitInfoExample : MonoBehaviour
{
    ListRequest m_ListRequest;
    
    void Start()
    {
        Debug.Log("Listing packages and looking for a git package...");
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
                    if (package.git != null)
                    {
                        Debug.Log($"Git package found: {package.name}");
                        Debug.Log($"- Repository: {package.repository.url}");
                        Debug.Log($"- Revision: {package.git.revision}");
                        Debug.Log($"- Commit Hash: {package.git.hash}");
                    }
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
- [Package Manager Git URLs](../Manual/upm-git.md)

### Properties

| Property | Description |
| --- | --- |
| [hash](PackageManager.GitInfo-hash.md) | Returns the resolved Git commit hash for the requested revision for this package. |
| [revision](PackageManager.GitInfo-revision.md) | Returns the requested Git revision for the Git package. |
