---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/VersionControl.Provider.Status.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/VersionControl.Provider.Status.html"
source_sha256: 7ab1f193eb86dba731ad3efcbf1541e775aa18d2e84005e59215d630f4b0dd47
---

# [Provider](VersionControl.Provider.md).Status

## Declaration

```csharp
public static VersionControl.Task Status(VersionControl.AssetList assets);
```

## Declaration

```csharp
public static VersionControl.Task Status(VersionControl.Asset asset);
```

## Declaration

```csharp
public static VersionControl.Task Status(VersionControl.AssetList assets,
bool recursively);
```

## Declaration

```csharp
public static VersionControl.Task Status(VersionControl.Asset asset,
bool recursively);
```

## Declaration

```csharp
public static VersionControl.Task Status(string[] assets);
```

## Declaration

```csharp
public static VersionControl.Task Status(string[] assets,
bool recursively);
```

## Declaration

```csharp
public static VersionControl.Task Status(string asset);
```

## Declaration

```csharp
public static VersionControl.Task Status(string asset,
bool recursively);
```

### Parameters

| Parameter | Description |
| --- | --- |
| assets | The asset list to fetch state information for. |
| asset | The asset to fetch state information for. |
| recursively | If any assets specified are folders this flag will get status for all descendants of the folder as well. |

### Description

Starts a task that will fetch the most recent status about the asset or assets from the revision control system.

The updated assets can be access through the task's assetList property once it has completed.

```csharp
using System.Collections.Generic;
using UnityEditor;
using UnityEditor.VersionControl;
using UnityEngine;

public class EditorScript : MonoBehaviour
{
    [MenuItem("Version Control/Status")]
    public static void ExampleStatus()
    {
        AssetList assets = new AssetList();
        assets.Add(Provider.GetAssetByPath("Assets/ExampleAsset.cs"));
        Task t = Provider.Status(assets);
        t.Wait();
        t.assetList.ForEach(asset => Debug.Log(asset.name + " " + asset.state.ToString()));
    }
}
```

The example code above will check the status of the given example asset and its .meta file and output that information into the console.
