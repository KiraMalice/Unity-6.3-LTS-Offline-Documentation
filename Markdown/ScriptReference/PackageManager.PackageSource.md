---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PackageManager.PackageSource.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PackageManager.PackageSource.html"
source_sha256: c3f1d89e82c97f9d22e1f411f2056836f609252933a14f08029bbced9227855a
---

# PackageSource

enumeration

[Switch to Manual](../Manual/class-PackageManager.md "Go to PackageManager Component in the Manual")

## Declaration

```csharp

```

### Description

This enumeration indicates the source from which a package was installed.

- The source information can help you determine how a package was installed and how it can be updated.
- You can modify embedded and local packages.

```csharp
using System;
using UnityEngine;
using UnityEditor.PackageManager;
using UnityEditor.PackageManager.Requests;

[ExecuteInEditMode]
public class PackageSourceExample : MonoBehaviour
{
    ListRequest m_ListRequest;
    
    void Start()
    {
        Debug.Log("Listing packages and getting their source...");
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
                    Debug.Log($"{package.name}: {package.source}");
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
- [Client](PackageManager.Client.md)
- [Embedded dependencies](../Manual/upm-embed.md)

### Properties

| Property | Description |
| --- | --- |
| [Unknown](PackageManager.PackageSource.Unknown.md) | The package source is unknown. |
| [Registry](PackageManager.PackageSource.Registry.md) | The package is from a registry. |
| [BuiltIn](PackageManager.PackageSource.BuiltIn.md) | The package is built-in and part of Unity. |
| [Embedded](PackageManager.PackageSource.Embedded.md) | The package is embedded in the Unity project. |
| [Local](PackageManager.PackageSource.Local.md) | The package is referenced by a local path. |
| [Git](PackageManager.PackageSource.Git.md) | The package is referenced directly by a Git URL. |
| [LocalTarball](PackageManager.PackageSource.LocalTarball.md) | The package is referenced by a local path pointing to a GZip tarball file. |
