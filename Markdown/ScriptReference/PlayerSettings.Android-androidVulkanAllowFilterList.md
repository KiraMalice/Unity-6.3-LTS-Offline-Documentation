---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PlayerSettings.Android-androidVulkanAllowFilterList.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PlayerSettings.Android-androidVulkanAllowFilterList.html"
source_sha256: f3715291bdfccfb948b50ff243506387c2cbcbc7067e42a138f02090e399bfb0
---

**Method group is Obsolete**

# [PlayerSettings.Android](PlayerSettings.Android.md).androidVulkanAllowFilterList

[Switch to Manual](../Manual/class-PlayerSettings.md "Go to PlayerSettings Component in the Manual")

## Declaration

```csharp
Obsolete 

public static AndroidDeviceFilterData[] androidVulkanAllowFilterList;
```

### Description

Specifies a list of AndroidDeviceFilterData parameters to allow Android devices to always use Vulkan API when running Unity applications.

Each parameter value in each AndroidDeviceFilterData entry is processed using logical AND operation to determine if the device matches the specified filter. The device is allowed to use Vulkan if its AndroidDeviceFilterData.vulkanApiVersionString and AndroidDeviceFilterData.driverVersionString values are greater than or equal to the specified filter values, and it meets the other specified filter values.  
  
If you enter the same values in the `PlayerSettings.Android.androidVulkanAllowFilterList` and PlayerSettings.Android.androidVulkanDenyFilterList lists, Unity ignores the filter.
