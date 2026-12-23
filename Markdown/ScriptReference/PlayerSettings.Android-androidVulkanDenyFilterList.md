---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PlayerSettings.Android-androidVulkanDenyFilterList.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PlayerSettings.Android-androidVulkanDenyFilterList.html"
source_sha256: beebf10542a37821daf7b8c1ba284e1d94a0ca3879ab5f6d21f51a5bc6c0b9e4
---

**Method group is Obsolete**

# [PlayerSettings.Android](PlayerSettings.Android.md).androidVulkanDenyFilterList

[Switch to Manual](../Manual/class-PlayerSettings.md "Go to PlayerSettings Component in the Manual")

## Declaration

```csharp
Obsolete 

public static AndroidDeviceFilterData[] androidVulkanDenyFilterList;
```

### Description

Specifies a list of AndroidDeviceFilterData parameters to restrict Android devices from using Vulkan API when running Unity applications.

Each parameter value in each AndroidDeviceFilterData entry is processed using logical AND operation to determine if the device matches the specified filter. The device is restricted from using Vulkan if its AndroidDeviceFilterData.vulkanApiVersionString and AndroidDeviceFilterData.driverVersionString values are less than or equal to the specified filter values, and it meets the other specified filter values.  
  
If you enter the same values in the PlayerSettings.Android.androidVulkanAllowFilterList and `PlayerSettings.Android.androidVulkanDenyFilterList` lists, Unity ignores the filter.
