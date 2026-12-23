---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Build.BuildPlayerProcessor.PrepareForBuild.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Build.BuildPlayerProcessor.PrepareForBuild.html"
source_sha256: 9288ee7452f53997478cdf4997799b46c58b8ed5637137cb81fb9be03d6c8bb5
---

# [BuildPlayerProcessor](Build.BuildPlayerProcessor.md).PrepareForBuild

## Declaration

```csharp
public void PrepareForBuild(Build.BuildPlayerContext buildPlayerContext);
```

### Parameters

| Parameter | Description |
| --- | --- |
| buildPlayerContext | The context for the scheduled Player build. |

### Description

Implement this function to receive a callback before a Player build starts.

You can use this function to customize the build before Unity starts building the Player. For example, the following code example demonstrates how to include streaming assets in the Player build without placing them in your project's `StreamingAssets` folder.  
  
Additional resources: [BuildPlayerContext.AddAdditionalPathToStreamingAssets](Build.BuildPlayerContext.AddAdditionalPathToStreamingAssets.md)

```csharp
class PrepareBuild : UnityEditor.Build.BuildPlayerProcessor
{
    public override void PrepareForBuild(UnityEditor.Build.BuildPlayerContext buildPlayerContext)
    {
        // Add data files to the Player build's StreamingAssets folder
        // Works for files located both inside and outside the Unity project

        buildPlayerContext.AddAdditionalPathToStreamingAssets("Assets/dataFromUnityProject.txt", "dataFromUnityProject.txt");

        buildPlayerContext.AddAdditionalPathToStreamingAssets("C:/Temp/dataOutsideUnityProject.txt", "dataOutsideUnityProject.txt");
    }
}
```
