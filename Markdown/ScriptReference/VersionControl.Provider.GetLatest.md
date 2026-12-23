---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/VersionControl.Provider.GetLatest.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/VersionControl.Provider.GetLatest.html"
source_sha256: e84b2a0c195f017633ac8858038ec34122a91153e894aad2284fa0216fc5cc63
---

# [Provider](VersionControl.Provider.md).GetLatest

## Declaration

```csharp
public static VersionControl.Task GetLatest(VersionControl.AssetList assets);
```

## Declaration

```csharp
public static VersionControl.Task GetLatest(VersionControl.Asset asset);
```

### Parameters

| Parameter | Description |
| --- | --- |
| assets | List of assets to update. |
| asset | Asset to update. |

### Description

Start a task for getting the latest version of an out of sync asset from the version control server.

Note that the [Provider.GetLatest](VersionControl.Provider.GetLatest.md) task does not solve file conflicts, in such cases consider using the [Provider.Resolve](VersionControl.Provider.Resolve.md) method as well.

```csharp
using System.Collections.Generic;
using UnityEditor;
using UnityEditor.VersionControl;
using UnityEngine;

public class EditorScript : MonoBehaviour
{
    [MenuItem("Version Control/GetLatest")]
    public static void ExampleGetLatest()
    {
        AssetList assets = new AssetList();
        assets.Add(Provider.GetAssetByPath("Assets/ExampleAsset.cs"));
        Task t = Provider.GetLatest(assets);
        t.Wait();
    }
}
```
