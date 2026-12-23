---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/VulkanDeviceFilterLists-vulkanDeviceDenyFilters.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/VulkanDeviceFilterLists-vulkanDeviceDenyFilters.html"
source_sha256: cb942da707bf3ec6832d68584bc8b23068525b2b15b65e972bc60c070da07755
---

# [VulkanDeviceFilterLists](VulkanDeviceFilterLists.md).vulkanDeviceDenyFilters

## Declaration

```csharp
public VulkanDeviceFilterData[] vulkanDeviceDenyFilters;
```

### Description

Specifies a list of [VulkanDeviceFilterData](VulkanDeviceFilterData.md) parameters to restrict Android devices from using Vulkan API when running Unity applications. This API is only available in the Unity Editor. The list is immutable at runtime.

Each parameter value in each [VulkanDeviceFilterData](VulkanDeviceFilterData.md) entry is processed using logical AND operation to determine if the device matches the specified filter. The device is restricted from using Vulkan if its [VulkanDeviceFilterData.vulkanApiVersionString](VulkanDeviceFilterData-vulkanApiVersionString.md) and [VulkanDeviceFilterData.driverVersionString](VulkanDeviceFilterData-driverVersionString.md) values are less than or equal to the specified filter values, and it meets the other specified filter values.  
  
If you enter the same values in the VulkanDeviceFilterLists.vulkanAllowFilterList and `VulkanDeviceFilterLists.vulkanDenyFilterList` lists, Unity ignores the filter.
