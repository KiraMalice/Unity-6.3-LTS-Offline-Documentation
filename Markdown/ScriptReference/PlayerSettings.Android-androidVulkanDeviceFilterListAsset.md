---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PlayerSettings.Android-androidVulkanDeviceFilterListAsset.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PlayerSettings.Android-androidVulkanDeviceFilterListAsset.html"
source_sha256: 9854f24d22374d38a4b99b0c99c0a17874ef68fad5b6df1c9e3b138d150cccd4
---

# [PlayerSettings.Android](PlayerSettings.Android.md).androidVulkanDeviceFilterListAsset

[Switch to Manual](../Manual/class-PlayerSettings.md "Go to PlayerSettings Component in the Manual")

## Declaration

```csharp
public static VulkanDeviceFilterLists androidVulkanDeviceFilterListAsset;
```

### Description

Specifies an [VulkanDeviceFilterLists](VulkanDeviceFilterLists.md) asset which provides filtering criteria for allowing or denying Android devices from using Vulkan API and selecting Graphics Jobs mode when running Unity applications.

This replaces both PlayerSettings.Android.androidVulkanAllowFilterList and PlayerSettings.Android.androidVulkanDenyFilterList as it contains the same functionality but extended. Refer to [VulkanDeviceFilterLists](VulkanDeviceFilterLists.md) for additional information.

```csharp
using UnityEngine;
using UnityEditor;
using UnityEditor.Build;

public class AndroidVulkanDeviceFilterListAssetSample : MonoBehaviour
{
    static string assetName = "New Vulkan Device Filter";
    [MenuItem("Build/Android Vulkan Device Filter List Sample")]
    public static void BuildAndroidVulkanDeviceFilterListAssetSample()
    {
        PlayerSettings.SetScriptingBackend(NamedBuildTarget.Android, ScriptingImplementation.IL2CPP);
        PlayerSettings.Android.targetArchitectures = AndroidArchitecture.ARM64;
        
        VulkanDeviceFilterLists myVulkanDeviceList = Resources.Load<VulkanDeviceFilterLists>(assetName);
        //Set myVulkanDeviceList to androidVulkanDeviceFilterListAsset
        PlayerSettings.Android.androidVulkanDeviceFilterListAsset = myVulkanDeviceList;
        
        BuildPlayerOptions options = new BuildPlayerOptions();
        options.scenes = new[] { "Assets/Scenes/SampleScene.unity" };
        options.locationPathName = "Build/AndroidBuild.apk";
        options.target = BuildTarget.Android;
        options.targetGroup = BuildTargetGroup.Android;
        BuildPipeline.BuildPlayer(options);
    }
}
```
