---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/BuildAssetBundleOptions.None.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/BuildAssetBundleOptions.None.html"
source_sha256: b0ac0134ff6f067b8347e3fed7bddfab47d4d86208d88d95aaeeb9421a9a5c3a
---

# [BuildAssetBundleOptions](BuildAssetBundleOptions.md).None

## Declaration

```csharp

```

### Description

Build assetBundle without any special option.

```csharp
//Create a folder (right click in the Assets folder and go to Create>Folder), and name it “Editor” if it doesn’t already exist
//Place this script in the Editor folder

//This script creates a new Menu named “Build Asset” and new option within the menu named “Normal” and “Dry Run Build”. Click these menu items to build an AssetBundle into a folder.

using UnityEngine;
using UnityEditor;

public class Example
{
    //Creates a new menu (Build Asset Bundles) and item (Normal) in the Editor
    [MenuItem("Build Asset Bundles/Normal")]
    static void BuildABsNone()
    {
        //Build AssetBundles with no special options
        //They will be written in the custom folder ("MyAssetBuilds") which needs to exist prior to this call.
        BuildPipeline.BuildAssetBundles("Assets/MyAssetBuilds", BuildAssetBundleOptions.None, BuildTarget.StandaloneOSX);
    }

    //Creates a new item (Dry Run Build) in the new Build Asset Bundles menu
    [MenuItem("Build Asset Bundles/Dry Run Build")]
    static void BuildABsDry()
    {
        //Build the AssetBundles in dry run build mode
        BuildPipeline.BuildAssetBundles("Assets/MyAssetBuilds", BuildAssetBundleOptions.DryRunBuild, BuildTarget.StandaloneOSX);
    }
}
```
